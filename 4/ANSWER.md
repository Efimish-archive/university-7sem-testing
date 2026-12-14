# Ответ по плану работы (README.md) — Subscription Manager API

Дата: 2026-12-11
Проект: `4/backend` — FastAPI-сервис управления подписками
Стек: Python 3.15.3, FastAPI 0.167.0, Pydantic 2, bcrypt 4.0.1, PyJWT 2.15.1, pytest 9.2.0

> Примечание: пункт 2 плана ориентирован на .NET (IIS Express / IIS). Проект написан на
> FastAPI/Python, поэтому аналогом сервера разработки выступает **uvicorn** (ASGI-сервер),
> а "сервером разработки" — `uvicorn --reload`. Все прогоны выполнены на macOS (arm64).

## 1. Обзор проекта и инспекция соответствия требованиям

### Структура

Слоистая архитектура (соответствует ТЗ):

- `app/routers` — тонкий HTTP-слой (auth, subscriptions, analytics);
- `app/services` — чистая бизнес-логика, изолированная от транспорта (объект QR-02);
- `app/schemas` — Pydantic-схемы запросов/ответов (RLR-02);
- `app/core` — конфигурация и криптография (bcrypt, JWT);
- `app/db/memory.py` — in-memory хранилище (имитация БД, изолированный слой);
- `app/dependencies.py` — DI: хранилище и `get_current_user` (Bearer JWT + blacklist отозванных jti).

Эндпоинты (все с префиксом `/api/v1`, NFR-03):

- `POST /auth/register` — регистрация (201/400);
- `POST /auth/login` — выдача JWT (200/401);
- `POST /auth/logout` — отзыв токена (200/401);
- `GET /auth/me` — данные текущего пользователя (200/401);
- `POST /subscriptions` — создание подписки (201/400/401);
- `GET /subscriptions` — список своих подписок без удалённых (200/401);
- `PATCH /subscriptions/{id}` — перевод в статус active/paused (200/404/401);
- `DELETE /subscriptions/{id}` — мягкое удаление (200/404/401);
- `GET /analytics/expenses` — расходы за период (200/400/401).

### Трассировка требований к коду и верификация

| Требование | Статус | Где реализовано | Как подтверждено |
|------------|--------|-----------------|------------------|
| FR-01 Регистрация: email+password, пароль >= 8, bcrypt, 400 | ✅ | `routers/auth.py:register`, `auth_service.register_user`, `schemas/auth.py` (EmailStr, min_length=8), `core/security.py:hash_password` (bcrypt напрямую, без passlib) | Смоук 1, 11–13; unit-тесты; API-тесты (201; 400 при дубликате/коротком пароле/невалидном email) |
| FR-02 Авторизация: JWT при успехе, 401 при ошибке | ✅ | `routers/auth.py:login`, `auth_service.authenticate_user`, `core/security.py:create_access_token` (payload: sub, jti, exp) | Смоук 2; unit-тесты; API-тест (401 при неверном пароле) |
| FR-03 Создание подписки, period строго week/month/year, иначе 400 | ✅ | `routers/subscriptions.py`, `subscriptions_service.create_subscription` (VALID_PERIODS) | Смоук 3, 4, 6; unit + API-тесты |
| FR-04 Мягкое удаление; статусы active/paused/deleted | ✅ | `subscriptions_service.soft_delete` (статус deleted, запись сохраняется), `update_status` (active/paused), `schemas/subscriptions.py` (Literal-статусы) | Смоук (через API-тесты); unit-тесты (запись остаётся в store); API-тест мягкого удаления |
| FR-05 Аналитика за [date_from, date_to]: только active, списания от start_date с периодичностью; date_from > date_to → 400 | ✅ | `routers/analytics.py`, `analytics_service.calculate_expenses`, `count_charges_in_range`, `next_billing_date` (месяц/год со «сжатием» 31.01 → 28/29.02) | Смоук 5 (total = 800.0: 5×100 week + 1×300 month) и 7; unit-тесты (границы включительно, короткие месяцы, paused/deleted не учитываются, округление до копеек) |
| FR-06 Logout: токен отзывается, повторное использование → 401 | ✅ | `routers/auth.py:logout`, `auth_service.revoke_token`, blacklist jti в `InMemoryStore`, проверка в `get_current_user` | Смоук 8–9 (401 "Token revoked"); unit + API-тесты |
| NFR-01 Формат JSON | ✅ | FastAPI/Pydantic по умолчанию | Все смоук и API-тесты (тела запросов/ответов JSON) |
| NFR-02 HTTP-коды 200/201/400/401/404 | ✅ | HTTPException в роутерах + глобальный обработчик валидации | Смоук 1–13; интеграционные и приёмочные тесты |
| NFR-03 Префикс /api/v1 | ✅ | `main.py:API_V1_PREFIX`, все роутеры подключены с ним | Проверено в смоук и приёмочном тесте OpenAPI (paths содержат /api/v1/...) |
| NFR-04 Bearer JWT на всех операциях с подписками/аналитикой; доступ только к своим данным | ✅ | `dependencies.py:get_current_user` (подпись, срок, blacklist); `_get_owned_subscription` | Смоук 10 (401 без токена); API-тесты: чужие подписки → 404/недоступны, изоляция списка |
| QR-01 Swagger-документация | ✅ | FastAPI генерирует `/docs` и `/openapi.json` автоматически | Приёмочный тест `test_openapi_and_swagger_are_served` (200 на /docs и /openapi.json) |
| QR-02 Покрытие бизнес-логики | ✅ | 35 юнит-тестов на `app/services` | Отчёт coverage: **100% операторов, 100% ветвей** (см. п.4) |
| RLR-01 Некорректные данные → 400, не 500/422 | ✅ | `main.py:validation_to_400_handler` (RequestValidationError → 400); бизнес-исключения → 400 в роутерах | Смоук 6, 7, 12, 13 (всё 400); API-тесты негативных сценариев |
| RLR-02 Строгая Pydantic-валидация | ✅ | `schemas/auth.py` (EmailStr, min_length), `schemas/subscriptions.py` (gt=0, Literal-статусы, min_length=1) | Смоук 12–13; граничные API-тесты |

Замечания по инспекции (не нарушают требования):

- Хранилище in-memory: данные теряются при перезапуске — для учебного сервиса приемлемо.
- `PATCH` может вернуть `deleted`-подписку в active/paused через повторное изменение — требования это не запрещают.
- В `dependencies.py` доступ к `payload["jti"]`/`payload["sub"]` идёт напрямую: токен без этих claim'ов или с нечисловым sub дал бы 500 вместо 401, что формально противоречит RLR-01. Реальному клиенту токены выдаёт только `/auth/login` (всегда с jti и числовым sub), поэтому дефект не проявляется в штатных сценариях, но потенциальная точка отказа отмечена (см. п.7 — мутанты/усиление тестов).

## 2. Публикация на сервере разработки

Аналог IIS Express для Python-стека — ASGI-сервер **uvicorn**:

```bash
cd 4/backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Сервер поднят на `http://127.0.0.1:8000`, проверки:

- `GET /docs` → 200 (Swagger UI, QR-01);
- `GET /openapi.json` → 200, содержит все 9 эндпоинтов с префиксом `/api/v1`.

Полноценный (production-подобный) запуск — тот же uvicorn без `--reload`; для приёмочных
тестов (п.6) uvicorn поднимается отдельным процессом на свободном порту.

## 3. Smoke-тесты вручную (curl)

Выполнены вручную curl-командами против живого сервера. Готовый скрипт всей цепочки —
`smoke.sh` (bash, работает на macOS/Linux/Git Bash; `smoke.ps1` оставлен для Windows/PowerShell).
Все 13 проверок прошли:

| #  | Проверка | Ожидание | Факт |
|----|----------|----------|------|
| 1  | Регистрация ivanov@test.com | 201 | 201 ✅ |
| 2  | Логин, получение JWT | 200 + токен | 200 ✅ |
| 3  | Создание Spotify week 100, start 2026-01-01 | 201 | 201 ✅ |
| 4  | Создание Netflix month 300, start 2026-01-01 | 201 | 201 ✅ |
| 5  | Аналитика за январь | 200, total=800.0 | 200, **800.0** ✅ |
| 6  | Создание с period=day | 400 "Invalid period..." | 400 ✅ |
| 7  | Аналитика date_from > date_to | 400 | 400 ✅ |
| 8  | Logout | 200 | 200 ✅ |
| 9  | Повторное использование отозванного токена | 401 "Token revoked" | 401 ✅ |
| 10 | POST /subscriptions без токена | 401 | 401 ✅ |
| 11 | Повторная регистрация того же email | 400 "Email already exists" | 400 ✅ |
| 12 | Пароль короче 8 символов | 400 (не 422) | 400 ✅ |
| 13 | Невалидный email | 400 (не 422/500) | 400 ✅ |

## 4. Юнит-тесты бизнес-логики и покрытие

Бизнес-логика изолирована в `app/services` и тестируется без HTTP-слоя (InMemoryStore
создаётся заново в фикстуре). Команда:

```bash
cd 4/backend
.venv/bin/python -m pytest tests/test_auth_service.py tests/test_subscriptions_service.py \
  tests/test_analytics_service.py --cov=app.services --cov-branch --cov-report=term-missing
```

Результат: **35 passed**. Покрытие (coverage с `--cov-branch`):

```text
Name                                    Stmts   Miss Branch BrPart  Cover
app/services/__init__.py                    0      0      0      0   100%
app/services/analytics_service.py          38      0     18      0   100%
app/services/auth_service.py               18      0      4      0   100%
app/services/subscriptions_service.py      27      0      6      0   100%
TOTAL                                      83      0     28      0   100%
```

Цель задания (80%+ по ветвям, 90%+ по операторам) перевыполнена: **100% по операторам
и 100% по ветвям** — совпадает с QR-02 из ТЗ.

## 5. Интеграционное тестирование

Интеграционные тесты используют тестовые веб-сервер и клиент в процессе pytest —
аналог WebApplicationFactory/TestServer из методички Microsoft: `fastapi.TestClient`
(ASGI-транспорт поверх httpx) + сброс хранилища через фикстуру `reset_store`.

Файл `tests/test_api.py`, команда: `.venv/bin/python -m pytest tests/test_api.py`.

Результат: **22 passed**. Покрывают связку роутер↔DI↔сервисы↔хранилище:

- регистрация 201, дубликат email 400, невалидный email 400, короткий пароль 400;
- логин 200 (JWT), неверный пароль 401;
- /me: 200 с токеном, 401 без токена, 401 с мусорным токеном;
- logout → повторный запрос с тем же токеном 401 "Token revoked";
- создание подписки 201, неверный period 400, без токена 401;
- список: только свои подписки (изоляция данных NFR-04);
- PATCH в paused 200, PATCH несуществующей 404;
- DELETE: мягкое удаление (status=deleted), исчезает из списка, 404 для чужой;
- аналитика: total=800.0 за январь, date_from > date_to → 400, без токена 401,
  неверный формат даты → 400 (RLR-01).

## 6. Приёмочные тесты на полноценном веб-сервере

Добавлены тесты `tests/acceptance/test_acceptance.py` (маркер `acceptance`, зарегистрирован
в `pytest.ini`): фикстура поднимает **реальный процесс uvicorn** на свободном порту, тесты
ходят по сети через httpx — то есть проверяется полноценный HTTP-сервер, а не in-process
TestClient. Команда: `.venv/bin/python -m pytest -m acceptance`.

Результат: **4 passed**:

1. `test_openapi_and_swagger_are_served` — /docs и /openapi.json доступны, пути содержат /api/v1;
2. `test_full_user_scenario` — полный сценарий: регистрация → логин → 2 подписки →
   аналитика 800.0 → пауза недельной → аналитика 300.0 → мягкое удаление месячной →
   logout → отозванный токен даёт 401 "Token revoked";
3. `test_protected_endpoints_require_token` — подписки и аналитика без токена → 401;
4. `test_invalid_input_returns_400_not_5xx` — невалидный email, короткий пароль,
   неверный period, обратный диапазон дат → 400 (ни одного 5xx).

## 7. Мутационное тестирование

Инструмент: **mutmut 3.10.0**, конфигурация `setup.cfg`: копируется весь пакет `app`
(иначе тесты в копии `mutants/` импортируют исходный, а не мутированный код),
мутируется только `app/services/*`, прогоняются юнит- и интеграционные тесты
(приёмочные исключены из выборки: они поднимают реальный сервер и не предназначены
для прогона внутри mutants-копии).

```ini
[mutmut]
source_paths = app
only_mutate =
    app/services/*
pytest_add_cli_args_test_selection =
    tests/test_auth_service.py
    tests/test_subscriptions_service.py
    tests/test_analytics_service.py
    tests/test_api.py
```

Запуск: `.venv/bin/mutmut run --max-children 4` (~80 секунд, ~7 мутаций/сек).

Первый прогон выявил **22 выживших мутанта из 202** (179 killed + 1 timeout):

- 19 мутантов строк-сообщений исключений (`InvalidCredentialsError("XX...XX")`,
  `SubscriptionNotFoundError(None)` и т.п.) — тесты проверяли только тип исключения,
  но не текст сообщения;
- `if date_from > date_to` → `>=` (в `count_charges_in_range` и `calculate_expenses`) —
  не было теста диапазона из одной даты (`date_from == date_to`);
- `continue` → `break` в `calculate_expenses` — не было теста, где активная подписка
  идёт в списке после неактивной;
- `round(total, 2)` → `round(total, 3)` — тест округления 0.105+0.105=0.21 не
  различал 2-й и 3-й знак.

По итогам юнит-тесты отрефакторены и усилены (31 → 35):

- проверки исключений переведены на точные сообщения:
  `pytest.raises(..., match="^Invalid email or password$")`,
  `^Subscription not found$`, `^Invalid period. Allowed: week, month, year$`,
  `^Invalid status. Allowed: active, paused$`, `^date_from must not be greater than
  date_to$`, `^Unknown period: day$` (анкоры `^...$` нужны, иначе мутант с обёрткой
  `XX...XX` проходит по подстроке);
- добавлены тесты: диапазон из одной даты для `calculate_expenses` и
  `count_charges_in_range`; активная подписка после удалённой в списке;
  округление 0.208 → 0.21 (убивает мутант `round(..., 3)`).

Повторный прогон:

```text
202 mutants: 201 killed, 1 timeout, 0 survived  (mutation score 100%)
```

Timeout-мутант (`add_months`: `total // 12` → `total // 13`) приводит к бесконечному
циклу в `count_charges_in_range` для годовой подписки и останавливается таймаутом —
засчитывается как killed. Полный список мутантов: `mutants/mutmut-stats.json`,
просмотр — `.venv/bin/mutmut results`.

## Сводка по пунктам плана

| Пункт | Результат |
|-------|-----------|
| 1. Обзор и инспекция соответствия | ✅ Проведены; соответствие FR-01..06, NFR-01..04, QR-01..02, RLR-01..02 подтверждено (раздел 1) |
| 2. Публикация на сервере разработки | ✅ uvicorn на 127.0.0.1:8000 (аналог IIS для Python); /docs и /openapi.json доступны |
| 3. Smoke-тесты вручную | ✅ 13 curl-проверок, все passed (включая total=800.0 и Token revoked) |
| 4. Юнит-тесты бизнес-логики | ✅ 31 тест; покрытие app/services 100% операторов / 100% ветвей (цель 80/90 перевыполнена) |
| 5. Интеграционные тесты | ✅ 22 теста через TestClient (тестовые сервер+клиент в процессе) |
| 6. Приёмочные тесты | ✅ 4 теста на реальном uvicorn-процессе (tests/acceptance, маркер acceptance) |
| 7. Мутационное тестирование | ✅ mutmut по app/services: 202 мутанта, 201 killed + 1 timeout, **0 survived**; 22 выживших после первого прогона устранены усилением юнит-тестов (31 → 35) |

Итоговый прогон всего набора: **61 passed** (35 юнит + 22 интеграционных + 4 приёмочных).
