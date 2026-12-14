#!/usr/bin/env bash
# ============================================================
# Смоук-тесты Subscription Manager API (ПР3, часть 2)
#
# Требуется работающий сервер в ДРУГОМ терминале:
#   cd backend  ->  uvicorn app.main:app --reload
#
# Запуск этого скрипта (из папки backend):
#   ./smoke.sh
#
# Примечание: повторный запуск без перезапуска сервера даст на
# шаге 1 ошибку 400 "Email already exists" - это нормально.
# Для чистого прогона перезапусти сервер (Ctrl+C, снова uvicorn).
# ============================================================

base="http://127.0.0.1:8000/api/v1"
passed=0
failed=0

# smoke <ожидаемый код> <метод> <путь> [тело] [токен]
smoke() {
  local expected="$1" method="$2" path="$3" body="$4" token="$5"
  local args=(-s -w $'\n%{http_code}' -X "$method" "$base$path" -H "Content-Type: application/json")
  [ -n "$token" ] && args+=(-H "Authorization: Bearer $token")
  [ -n "$body" ] && args+=(-d "$body")

  local out code text
  out="$(curl "${args[@]}")"
  code="${out##*$'\n'}"
  text="${out%$'\n'*}"

  echo "$text"
  if [ "$code" = "$expected" ]; then
    echo "[HTTP $code OK]"
    passed=$((passed + 1))
  else
    echo "[HTTP $code] ожидался $expected <-- FAIL"
    failed=$((failed + 1))
  fi
}

echo "=== 1. Регистрация: POST /auth/register (ожидается 201) ==="
smoke 201 POST /auth/register '{"email":"ivanov@test.com","password":"password123"}'

echo "=== 2. Авторизация: POST /auth/login, получение JWT (ожидается 200) ==="
login_out="$(curl -s -X POST "$base/auth/login" -H "Content-Type: application/json" -d '{"email":"ivanov@test.com","password":"password123"}')"
token="$(python3 -c 'import sys,json;print(json.load(sys.stdin).get("access_token",""))' <<<"$login_out")"
if [ -n "$token" ]; then
  echo "{\"access_token\": \"$token\", \"token_type\": \"bearer\"}"
  echo "[HTTP 200 OK]"
  passed=$((passed + 1))
else
  echo "Токен не получен, продолжать нет смысла."
  echo "$login_out"
  exit 1
fi

echo "=== 3. Создание подписки Spotify, week, 100 (ожидается 201) ==="
smoke 201 POST /subscriptions '{"title":"Spotify","amount":100.0,"period":"week","start_date":"2026-01-01"}' "$token"

echo "=== 4. Создание подписки Netflix, month, 300 (ожидается 201) ==="
smoke 201 POST /subscriptions '{"title":"Netflix","amount":300.0,"period":"month","start_date":"2026-01-01"}' "$token"

echo "=== 5. Аналитика за январь (ожидается 200 и total_expenses = 800.0) ==="
smoke 200 GET "/analytics/expenses?date_from=2026-01-01&date_to=2026-01-31" "" "$token"

echo "=== 6. Неверный период day (ожидается 400, Invalid period) ==="
smoke 400 POST /subscriptions '{"title":"X","amount":10.0,"period":"day"}' "$token"

echo "=== 7. Некорректный диапазон дат: date_from > date_to (ожидается 400) ==="
smoke 400 GET "/analytics/expenses?date_from=2026-02-01&date_to=2026-01-01" "" "$token"

echo "=== 8. Выход: POST /auth/logout (ожидается 200, токен отзывается) ==="
smoke 200 POST /auth/logout "" "$token"

echo "=== 9. Повторное использование отозванного токена (ожидается 401, Token revoked) ==="
smoke 401 GET /auth/me "" "$token"

echo
echo "=== Готово: $passed passed, $failed failed. Ожидание: 201 / 200 / 201 / 201 / 200 (800.0) / 400 / 400 / 200 / 401 ==="
[ "$failed" -eq 0 ]
