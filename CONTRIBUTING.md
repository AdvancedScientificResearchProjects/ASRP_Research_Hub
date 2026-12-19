# Внесение изменений / Contributing

[ASRP_Research_Hub](README.md) › Внесение изменений / Contributing

## РУССКАЯ ВЕРСИЯ

Хаб — реестр, поэтому любое изменение сохраняет происхождение данных и не меняет смысл источников
молча.

1. Работайте в отдельной ветке и открывайте pull request в `main`.
2. Добавляя или меняя исследование или публикацию, следуйте правилам в [`docs/agents/MAINTAINING.md`](docs/agents/MAINTAINING.md):
   DOI сверяется со страницей статьи, RG ID только справочно, тяжёлые репозитории подключаются
   gitlink-указателем.
3. Вносите одно и то же изменение в оба README — [`README.md`](README.md) (английский) и
   [`README.ru.md`](README.ru.md) (русский) — и в [`metadata.yaml`](metadata.yaml).
4. Утверждение, которое нельзя подтвердить источником, помечается ⚠ с оговоркой, а не подаётся как факт.
5. Сообщения коммитов — в формате Conventional Commits (`docs(registry): …`, `chore(studies): …`).
6. Никогда не добавляйте секреты и персональные данные — см. [`SECURITY.md`](SECURITY.md).

---

## ENGLISH VERSION

The hub is a registry, so every change preserves provenance and never silently alters the meaning
of a source.

1. Work on a separate branch and open a pull request into `main`.
2. When adding or changing a study or publication, follow the rules in [`docs/agents/MAINTAINING.md`](docs/agents/MAINTAINING.md):
   the DOI is checked against the paper's page, the RG ID is reference-only, heavy repositories are
   connected as gitlink pointers.
3. Make the same change in both READMEs — [`README.md`](README.md) (English) and
   [`README.ru.md`](README.ru.md) (Russian) — and in [`metadata.yaml`](metadata.yaml).
4. A claim that a source cannot confirm is flagged ⚠ with a caveat, not presented as fact.
5. Commit messages follow Conventional Commits (`docs(registry): …`, `chore(studies): …`).
6. Never add secrets or personal data — see [`SECURITY.md`](SECURITY.md).
