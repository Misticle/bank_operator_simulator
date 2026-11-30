# Журнал ментора (AI Log)

### Контекст студента и проекта:
* **Курс:** Яндекс Практикум, «Python-разработчик» (151 когорта).
* **Пройденный материал:** 
  * Спринт 1–2: Базовый синтаксис, коллекции (`dict`, `list`, `tuple`), функции.
  * Спринт 3: ООП (`Client`, `Bank`), dunder-методы (`__str__`), декораторы (`@require_admin`).
  * Спринт 4: Кастомные исключения (`exceptions.py`), работа с файлами и путями (`pathlib`, `open`, `zipfile`), `pytest` (`assert`, `@pytest.mark.parametrize`, `@pytest.fixture`, `conftest.py`, `pytest.raises`, `monkeypatch`).
* **Текущая цель:** Самостоятельная разработка пет-проекта «Симулятор — оператор банка».

---

### Принципы взаимодействия ментора:
1. **Код пишет студент:** Ментор не даёт готовых простыней кода — объясняет концепции с нуля на простых примерах, даёт наводящие вопросы, алгоритмы и проводит строгое код-ревью.
2. **Строгий Read-Only режим для кода:** Файлы исходного кода (`src/`, `tests/`) редактирует только студент. Ментор может обновлять документацию в `notes/` по запросу.
3. **Постепенность и прозрачность:** Не усложнять наперёд, объяснять каждую новую библиотеку в песочнице `experimental/`.

---

### Прогресс по этапам (на 2026-11-29):
* [x] Настроено окружение (`venv`, `pytest 9.2.0`, `ruff`, `flake8`, `mypy`, Git/SSH).
* [x] **Этап 1 (MVP 1):** Классы `Client` (табличный вывод с выравниванием в `__str__`) и `Bank` в `src/bank_operator_simulator/models.py`.
* [x] **Этап 2 (Кредиты, исключения, тесты):**
  * Иерархия кастомных исключений в `src/bank_operator_simulator/exceptions.py`.
  * Методы `add_client`, `get_client`, `deposit_money`, `issue_loan`, `repay_loan`, `show_reserves`.
  * 11 unit-тестов в `tests/test_bank.py` + фикстуры и `monkeypatch` для `input()` в `tests/conftest.py` (все 11 `PASSED`).
* [x] **Этап 3 (Безопасность):** Декоратор `@require_admin` в `src/bank_operator_simulator/security.py`.
* [x] **Консольное меню:** Полноценный CLI в `src/main.py` (пункты `1`–`8` и `0`).
* [x] **Этап 4 (Файлы, zip, Налоговая):**
  * Логирование транзакций в `reports/audit.log` (`log_transaction`).
  * Генерация отчёта и упаковка в `.zip` в `reports/to_tax/` (`create_tax_report` с `zipfile.ZipFile` и `ZIP_DEFLATED`).
  * Ветка `stage_4_tax` влита в `main`, создана новая ветка `TUI_V_01` под TUI.
* [x] **Документация (2026-11-29):**
  * Заполнены `README.md` и `CHANGELOG.md` на английском языке (по стандартам Keep a Changelog и SemVer, сверено с `git log` и структурой модулей).
* [x] **Интерактивное TUI-меню (`TUI_V_01`, 2026-11-30):**
  * Проект переведён на единое окружение `.venv` (`uv`), удалено дублирующее `venv/`.
  * Меню и ввод в `src/main.py` переведены на `questionary` (`select`, `Choice`, `Separator`, `text`) с обработкой отмены через `Ctrl+C` (`None`).
  * Добавлен валидатор `not_empty` для всех `questionary.text(...)` (защита от пустого ввода/пробелов).
  * `src/main.py` проверен через `ruff` и `flake8` (чисто), все 11 тестов `pytest` проходят.
  * Ветка `TUI_V_01` влита в `main` и удалена (`v0.5.0`).
* [x] **Этап 5: Portable-сборка под Linux (`stage_5_portable`, 2026-11-30):**
  * Реализованы `start.sh`, `install.sh` (установка в произвольную папку с `uv sync --no-dev`) и `build_portable.sh` (сборка чистого `dist/bank_operator_simulator-portable.tar.gz` — 39 КБ).
  * Проверено развёртывание в стороннюю папку `/home/alex/Desktop/bank_operator_testing` и генерация `reports/` внутри неё.
  * `dist/` добавлен в `.gitignore`, релиз зафиксирован как `v0.6.0`.

---

### Текущая точка старта для следующей сессии (патчи / доработки):
1. Продумать и оформить текстовый вывод в отчёте для налоговой (`reports.py`) + добавить тесты для `reports.py`.
2. Привести в порядок докстринги и стиль в `src/bank_operator_simulator/` по `flake8-docstrings` и `ruff`.
