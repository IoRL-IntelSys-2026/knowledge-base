"""Тестирование интерфейса командной строки оценщика."""

from argparse import ArgumentError
from importlib.resources import files
from typing import Final

import pytest

from . import parse_args


def test_args() -> None:
    """Тестирует обработчик аргументов."""
    with pytest.raises(ArgumentError):
        parse_args([], exit_on_error=False)
    with pytest.raises(ArgumentError):
        parse_args(
            ["--loglevel=nonexistent", "--model=whatever"], exit_on_error=False
        )
    with pytest.raises(ArgumentError):
        parse_args(
            ["--llm-address=sftp://localhost", "--model=whatever"],
            exit_on_error=False,
        )
    valid: Final = parse_args(["--model=whatever"], exit_on_error=False)
    assert valid.loglevel == "INFO"
    assert valid.dataset == files("evaluator.data").joinpath("dataset.csv")
    assert valid.model == "whatever"
    assert valid.llm_address == "http://localhost:8000/"
    assert valid.retriever_address == "http://localhost:8001/retrieve"
    assert valid.dataset.is_file()
