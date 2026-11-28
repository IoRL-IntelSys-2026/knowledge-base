# AGENTS.md

## Repo at a glance
- Static, Russian-language knowledge base for evaluating the RUDN student/admissions bot (TSK-EVL). There is no application code, package manager, build, test suite, or CI; verification is manual.
- All content lives in `data/`. Root `README.md` indexes the content and OpenSpec folders.
- Write and edit knowledge-base content in Russian. README files are bilingual (English + Russian); keep both sections in sync. Keep UTF-8, LF line endings, and existing typography (`ё`, `«»`, em dashes).

## Sources of truth
- `data/team2_question_qa/team2-questions.xlsx` — original workbook (4 data sheets). The sibling `.md` files are conversions:
  - `registry.md` — 332 canonical questions, one row each.
  - `groups.md` — 16 groups / 55 subgroups.
  - `editorial-remarks.md` — proposed rewrites; originals must stay unchanged.
  - `tech-sheet.md` — allowed statuses, topics, and user-type labels.
  - `INSTRUCTIONS.md` — editorial rules.
- `data/bot-questions.md` — numbered 1–333, but `191` is a section heading (`Наука, карьера, международное`), not a question. The canonical registry has no #191; do not add it just to make numbering contiguous.
- `data/tipy_polzovateley_RUDN.md` — 15 user types plus per-type and question→type indexes.
- `data/plan_pokrytiya_tem.md` — first batch of 20 questions.
- `data/katalog_istochnikov_RUDN.md` — 63 official sources for the first-batch topics only (sections 1, 2, 3, 4, 6, 10, 11, 12, 13, 16), not all 16 groups.
- `data/manual_check.md` — manual QA of 24 batch0 records; it is not the full registry.

## Derived HTML
- `data/*.html` are standalone interactive renderings of the same-named `.md` (search/filter UI, no external assets). No generator is checked in.
- If you change one of those `.md` files, update its `.html` counterpart too, or state explicitly that the HTML is stale.

## Content rules
- Never overwrite an original question or number. Put proposed wording in `editorial-remarks.md` or a separate column/file.
- Use only official RUDN or government sources. Record the exact quote, direct URL, section/page, and check date; separate facts from assumptions. If no answer exists, write `Ответ не найден в проверенных источниках`.
- Do not silently resolve contradictions between sources; record both versions and escalate.
- Use only the statuses from `tech-sheet.md`: `Черновик`, `Нужно уточнение`, `Нужен источник`, `На проверке`, `Нужна правка`, `Проверено`, `Утверждено`, `Архив`.
- Dates are point-in-time (sources checked 31.10.2026 / 14.11.2026; admissions 2026/27). Do not "refresh" years or claims without a new official source.

## Verification (no CI)
```bash
# registry must stay at 332 rows
grep -cE '^\| [0-9]+ \|' data/team2_question_qa/registry.md

# the only ID absent from 1..333 should be 191
comm -23 <(seq 1 333) \
  <(grep -oE '^\| [0-9]+ ' data/team2_question_qa/registry.md | grep -oE '[0-9]+' | sort -n)

# fixed counts
grep -cE '^\| [0-9]+\.[0-9]+ \|' data/team2_question_qa/groups.md     # 55
grep -cE '^\| [0-9]+ \|' data/katalog_istochnikov_RUDN.md             # 63
```

- The tables are large; edit targeted rows rather than reformatting whole tables, to keep diffs reviewable.
- When adding/removing a question, update `registry.md`, `groups.md`, `tipy_polzovateley_RUDN.md`, `plan_pokrytiya_tem.md`, and any affected totals together.
- There is no `.gitignore`; `.DS_Store` is untracked. Do not commit it.
