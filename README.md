# RUDN Bot Evaluation (TSK-EVL) / Оценка бота РУДН

[English](#english) · [Русский](#русский)

## English

A static knowledge base for evaluating the RUDN bot's answers: student and applicant questions, user types, topics, official sources, and manual review results.

### Repository structure

| Path | Contents |
|---|---|
| [`data/`](data/README.md) | Core materials: questions, user types, coverage plan, source catalog, and manual review. |
| [`data/team2_question_qa/`](data/team2_question_qa/README.md) | Registry of 332 questions, groups, editorial remarks, reference sheets, and the source Excel workbook. |
| [`openspec/`](openspec/README.md) | OpenSpec change-planning directory; not part of the knowledge base content. |
| [`AGENTS.md`](AGENTS.md) | Agent instructions: sources of truth, editing rules, and verification. |

### Core documents

| File | Contents |
|---|---|
| [`data/bot-questions.md`](data/bot-questions.md) | Source list of bot questions: 333 numbered items, of which 332 are questions (item 191 is a topic heading). |
| [`data/tipy_polzovateley_RUDN.md`](data/tipy_polzovateley_RUDN.md) | 15 user types, their needs, question distribution, and a full question → user types index. |
| [`data/plan_pokrytiya_tem.md`](data/plan_pokrytiya_tem.md) | First batch of 20 questions: user — topic — question count. |
| [`data/katalog_istochnikov_RUDN.md`](data/katalog_istochnikov_RUDN.md) | 63 official sources for the first-batch topics with relevance status and check date. |
| [`data/manual_check.md`](data/manual_check.md) | Manual review of 24 batch0 records: criteria, example analysis, remarks, and verified sources. |
| [`data/team2_question_qa/README.md`](data/team2_question_qa/README.md) | Group 2 materials: registry, groups, instructions, and source workbook. |

## Русский

Статическая база знаний для оценки ответов бота РУДН: вопросы студентов и абитуриентов, типы пользователей, темы, официальные источники и результаты ручной проверки.

### Структура репозитория

| Путь | Содержание |
|---|---|
| [`data/`](data/README.md) | Основные материалы: вопросы, типы пользователей, план покрытия, каталог источников и ручная проверка. |
| [`data/team2_question_qa/`](data/team2_question_qa/README.md) | Реестр 332 вопросов, группы, редакторские замечания, справочники и исходная Excel-таблица. |
| [`openspec/`](openspec/README.md) | Служебный каталог планирования изменений OpenSpec; не входит в контент базы знаний. |
| [`AGENTS.md`](AGENTS.md) | Инструкции для агентов: источники истины, правила редактирования и проверки. |

### Основные документы

| Файл | Содержание |
|---|---|
| [`data/bot-questions.md`](data/bot-questions.md) | Исходный список вопросов боту: 333 пункта, из которых 332 вопроса (пункт 191 — тематический заголовок). |
| [`data/tipy_polzovateley_RUDN.md`](data/tipy_polzovateley_RUDN.md) | 15 типов пользователей, их потребности, распределение вопросов и полный указатель «вопрос → типы пользователей». |
| [`data/plan_pokrytiya_tem.md`](data/plan_pokrytiya_tem.md) | Первая партия из 20 вопросов: пользователь — тема — количество вопросов. |
| [`data/katalog_istochnikov_RUDN.md`](data/katalog_istochnikov_RUDN.md) | 63 официальных источника по темам первой партии со статусом актуальности и датой проверки. |
| [`data/manual_check.md`](data/manual_check.md) | Ручная оценка 24 записей batch0: критерии, разбор примеров, замечания и проверенные источники. |
| [`data/team2_question_qa/README.md`](data/team2_question_qa/README.md) | Описание материалов группы 2: реестр, группы, инструкция и исходная таблица. |
