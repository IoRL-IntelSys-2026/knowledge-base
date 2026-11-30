# OpenSpec

[English](#english) · [Русский](#русский)

## English

Service directory for OpenSpec change planning. It is not part of the knowledge base content; it stores proposals, specifications, and tasks for project development.

### Structure

| Path | Contents |
|---|---|
| [`config.yaml`](config.yaml) | OpenSpec configuration: `spec-driven` schema, Russian as the artifact language. |
| [`changes/`](changes/) | Active change proposals. The current one is [`add-new-questions`](changes/add-new-questions/README.md). |
| [`changes/archive/`](changes/archive/) | Completed and archived changes. |
| [`specs/`](specs/) | Main project specifications after changes are approved. |

### Current change

`changes/add-new-questions/` is a proposal to add new questions to the RUDN bot knowledge base. Artifacts are created in order: `proposal` → `specs` → `design` → `tasks`.

Useful commands:

```bash
openspec list
openspec status --change add-new-questions
openspec instructions proposal --change add-new-questions
openspec validate add-new-questions
```

## Русский

Служебный каталог планирования изменений OpenSpec. Не является частью контента базы знаний; здесь хранятся предложения, спецификации и задачи по развитию проекта.

### Структура

| Путь | Содержание |
|---|---|
| [`config.yaml`](config.yaml) | Конфигурация OpenSpec: схема `spec-driven`, язык артефактов — русский. |
| [`changes/`](changes/) | Активные предложения изменений. Текущее — [`add-new-questions`](changes/add-new-questions/README.md). |
| [`changes/archive/`](changes/archive/) | Завершённые и заархивированные изменения. |
| [`specs/`](specs/) | Основные спецификации проекта после утверждения изменений. |

### Текущее изменение

`changes/add-new-questions/` — предложение добавить новые вопросы в базу знаний бота РУДН. Артефакты создаются по порядку: `proposal` → `specs` → `design` → `tasks`.

Полезные команды:

```bash
openspec list
openspec status --change add-new-questions
openspec instructions proposal --change add-new-questions
openspec validate add-new-questions
```
