"""Тестирует RAG с помощью LLM-судьи."""

__all__ = ["main", "parse_args", "run_retriever"]

import argparse
import asyncio
import datetime as dt
import logging
from importlib.resources import as_file, files
from importlib.resources.abc import Traversable
from os import environ, getenv
from pathlib import Path
from ssl import SSLContext, create_default_context
from typing import Final, NamedTuple, ReadOnly, TypedDict

environ["RAGAS_DO_NOT_TRACK"] = "true"

import certifi
import httpx
from openai import AsyncOpenAI
from pydantic import BaseModel, HttpUrl
from ragas import Dataset, experiment
from ragas.cache import DiskCacheBackend
from ragas.llms import llm_factory
from ragas.metrics.collections import (
    ContextEntityRecall,
    ContextPrecision,
    ContextRecall,
    ContextRelevance,
)

logger = logging.getLogger(__name__)


class RetrieverMetrics(NamedTuple):
    """Критерии оценивания контекстов, возвращаемых ретривером."""

    entity: ContextEntityRecall
    precision: ContextPrecision
    recall: ContextRecall
    relevance: ContextRelevance


class EvalRow(BaseModel):
    """Формат тестового датасета."""

    user_input: str
    reference: str


class HttpModel(BaseModel):
    """Модель-обёртка для HTTP-адресов."""

    url: HttpUrl


class RetrieverTestResult(TypedDict):
    """Результат тестирования ретривера на одном запросе."""

    user_input: ReadOnly[str]
    reference: ReadOnly[str]
    contexts: ReadOnly[list[str]]
    entity_recall: ReadOnly[float]
    precision: ReadOnly[float]
    context_recall: ReadOnly[float]
    context_relevance: ReadOnly[float]


def parse_args(
    args: list[str] | None, *, exit_on_error: bool = False
) -> argparse.Namespace:
    """Обрабатывает и проверяет переданные аргументы.

    Parameters
    ----------
    args : list of str, optional
        Список аргументов. Если None, получает аргументы из командной строки.
    exit_on_error : bool
        Выбирает, выходить или бросать исключение, если при обработке
        аргументов возникла ошибка. Нужно для программного использования
        обработчика.

    Returns
    -------
    argparse.Namespace
        Именное пространство с обработанными аргументами.
    """
    parser: Final = argparse.ArgumentParser(
        description=(
            "Оценивает качество ответов RAG-системы с использованием LLM-судьи."
        ),
        exit_on_error=exit_on_error,
    )
    parser.add_argument(
        "--loglevel",
        choices=("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"),
        default="INFO",
        help="Минимальный уровень журналирования.",
    )
    parser.add_argument(
        "--dataset",
        help=(
            "Путь до датасета с вопросами и ответами (по умолчанию %(default)s)."
        ),
        default=files("evaluator.data").joinpath("dataset.csv"),
        type=Path,
    )
    parser.add_argument(
        "--model",
        help="Название модели-судьи.",
        required=True,
    )
    parser.add_argument(
        "--llm-address",
        help="Адрес LLM-интерфейса.",
        type=lambda x: str(HttpModel(url=HttpUrl(x)).url),
        default="http://localhost:8000",
    )
    parser.add_argument(
        "--retriever-address",
        help="Адрес сервера ретривера.",
        type=lambda x: str(HttpModel(url=HttpUrl(x)).url),
        default="http://localhost:8001/retrieve",
    )
    return parser.parse_args(args)


@experiment()
async def run_retriever(
    row: EvalRow, metrics: RetrieverMetrics, address: str, ctx: SSLContext
) -> RetrieverTestResult:
    """Проверяет контексты, возвращаемые ретривером.

    Проверяет по метрикам Entity Recall, Context Precision,
    Context Recall и Context Relevance.

    Parameters
    ----------
    row : EvalRow
        Текущий вопрос и эталонный ответ из датасета.
    metrics : RetrieverMetrics
        Экземпляры метрик, по которым оцениваются контексты.
    address : str
        Адрес сервера ретривера.
    ctx : SSLContext
        Сертификаты для подключения с использованием HTTPS.

    Returns
    -------
    RetrieverTestResult
        Оценки ответа на текущий вопрос.
    """
    async with httpx.AsyncClient(verify=ctx) as client:
        response: Final = await client.post(
            address,
            json={"query": row.user_input, "top_k": 5},
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            timeout=30,
        )
        response.raise_for_status()
        data: Final = response.json()
    contexts: Final[list[str]] = [chunk["text"] for chunk in data["chunks"]]
    async with asyncio.TaskGroup() as tg:
        entity: Final = tg.create_task(
            metrics.entity.ascore(
                reference=row.reference,
                retrieved_contexts=contexts,
            )
        )
        precision: Final = tg.create_task(
            metrics.precision.ascore(
                user_input=row.user_input,
                reference=row.reference,
                retrieved_contexts=contexts,
            )
        )
        recall: Final = tg.create_task(
            metrics.recall.ascore(
                user_input=row.user_input,
                reference=row.reference,
                retrieved_contexts=contexts,
            )
        )
        relevance: Final = tg.create_task(
            metrics.relevance.ascore(
                user_input=row.user_input,
                retrieved_contexts=contexts,
            )
        )
    return {
        "user_input": row.user_input,
        "reference": row.reference,
        "contexts": contexts,
        "entity_recall": entity.result().value,
        "precision": precision.result().value,
        "context_recall": recall.result().value,
        "context_relevance": relevance.result().value,
    }


def _fetch_dataset(location: Path | Traversable) -> Dataset[EvalRow]:
    if isinstance(location, Traversable):
        with as_file(location) as f:
            return Dataset(
                name=f.stem,
                backend="local/csv",
                root_dir=f.parent,
                data_model=EvalRow,
            )
    else:
        return Dataset(
            name=location.stem,
            backend="local/csv",
            root_dir=location.parent,
            data_model=EvalRow,
        )


def main() -> None:
    """Точка входа в скрипт. Собирает аргументы и запускает проверку RAG."""
    args: Final = parse_args(None)
    logging.basicConfig(
        level=args.loglevel,
        format=(
            "%(asctime)s - %(module)s.%(funcName)s:%(lineno)d: "
            "%(levelname)s - %(message)s"
        ),
    )
    dataset: Final[Dataset[EvalRow]] = _fetch_dataset(args.dataset)
    client: Final = AsyncOpenAI(
        base_url=args.llm_address, api_key=getenv("LLM_API_KEY", "ollama")
    )
    cache: Final = DiskCacheBackend(
        str(Path(__file__).parents[2] / ".ragas_cache")
    )
    llm: Final = llm_factory(
        args.model,
        client=client,
        cache=cache,
    )
    ctx: Final = create_default_context(cafile=certifi.where())
    asyncio.run(
        run_retriever.arun(
            dataset,
            f"qdrant-retriever_{dt.datetime.now(dt.UTC).strftime('%F_%H_%M_%S')}",
            metrics=RetrieverMetrics(
                ContextEntityRecall(llm=llm),
                ContextPrecision(llm=llm),
                ContextRecall(llm=llm),
                ContextRelevance(llm=llm),
            ),
            address=args.retriever_address,
            ctx=ctx,
        )
    )
