"""Приемочные тесты на полноценном веб-сервере (uvicorn как отдельный процесс).

В отличие от интеграционных тестов (TestClient в процессе pytest), здесь
поднимается реальный HTTP-сервер на свободном порту, и весь пользовательский
сценарий гоняется через httpx по сети — как это делает внешний клиент.
"""
import socket
import subprocess
import sys
import time

import httpx
import pytest

BASE = "http://127.0.0.1:{port}/api/v1"


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def server():
    """Живой uvicorn-сервер на свободном порту; останавливается после тестов."""
    port = _free_port()
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", str(port)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    base = BASE.format(port=port)
    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            httpx.get(f"http://127.0.0.1:{port}/docs", timeout=1)
            break
        except httpx.TransportError:
            time.sleep(0.2)
    else:
        proc.kill()
        pytest.fail("Сервер не поднялся за 15 секунд")
    yield base
    proc.terminate()
    proc.wait(timeout=5)


@pytest.mark.acceptance
def test_openapi_and_swagger_are_served(server):
    root = server.removesuffix("/api/v1")

    openapi = httpx.get(f"{root}/openapi.json")
    assert openapi.status_code == 200
    assert "/api/v1/auth/register" in openapi.json()["paths"]

    docs = httpx.get(f"{root}/docs")
    assert docs.status_code == 200
    assert "swagger" in docs.text.lower()


@pytest.mark.acceptance
def test_full_user_scenario(server):
    email = "acceptance@test.com"
    password = "password123"

    # Регистрация -> логин
    r = httpx.post(f"{server}/auth/register", json={"email": email, "password": password})
    assert r.status_code == 201

    r = httpx.post(f"{server}/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200
    headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

    # Две подписки: недельная 100 и месячная 300 с 1 января
    for title, amount, period in (("Spotify", 100.0, "week"), ("Netflix", 300.0, "month")):
        r = httpx.post(
            f"{server}/subscriptions",
            headers=headers,
            json={"title": title, "amount": amount, "period": period, "start_date": "2026-01-01"},
        )
        assert r.status_code == 201

    # Январь: 5 недельных списаний по 100 + 1 месячное 300 = 800
    r = httpx.get(
        f"{server}/analytics/expenses",
        headers=headers,
        params={"date_from": "2026-01-01", "date_to": "2026-01-31"},
    )
    assert r.status_code == 200
    assert r.json()["total_expenses"] == 800.0

    # Пауза недельной подписки -> остается только месячная
    subs = httpx.get(f"{server}/subscriptions", headers=headers).json()
    weekly = next(s for s in subs if s["period"] == "week")
    r = httpx.patch(
        f"{server}/subscriptions/{weekly['id']}", headers=headers, json={"status": "paused"}
    )
    assert r.status_code == 200

    r = httpx.get(
        f"{server}/analytics/expenses",
        headers=headers,
        params={"date_from": "2026-01-01", "date_to": "2026-01-31"},
    )
    assert r.json()["total_expenses"] == 300.0

    # Мягкое удаление месячной подписки
    monthly = next(s for s in subs if s["period"] == "month")
    r = httpx.delete(f"{server}/subscriptions/{monthly['id']}", headers=headers)
    assert r.status_code == 200
    assert r.json()["status"] == "deleted"

    # Logout отзывает токен
    r = httpx.post(f"{server}/auth/logout", headers=headers)
    assert r.status_code == 200
    r = httpx.get(f"{server}/auth/me", headers=headers)
    assert r.status_code == 401
    assert r.json()["detail"] == "Token revoked"


@pytest.mark.acceptance
def test_protected_endpoints_require_token(server):
    assert httpx.get(f"{server}/subscriptions").status_code == 401
    r = httpx.get(
        f"{server}/analytics/expenses",
        params={"date_from": "2026-01-01", "date_to": "2026-01-31"},
    )
    assert r.status_code == 401


@pytest.mark.acceptance
def test_invalid_input_returns_400_not_5xx(server):
    r = httpx.post(
        f"{server}/auth/register", json={"email": "not-an-email", "password": "password123"}
    )
    assert r.status_code == 400

    r = httpx.post(
        f"{server}/auth/register", json={"email": "x@test.com", "password": "short"}
    )
    assert r.status_code == 400

    httpx.post(f"{server}/auth/register", json={"email": "x@test.com", "password": "password123"})
    token = httpx.post(
        f"{server}/auth/login", json={"email": "x@test.com", "password": "password123"}
    ).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    r = httpx.post(
        f"{server}/subscriptions",
        headers=headers,
        json={"title": "X", "amount": 10.0, "period": "day"},
    )
    assert r.status_code == 400

    r = httpx.get(
        f"{server}/analytics/expenses",
        headers=headers,
        params={"date_from": "2026-02-01", "date_to": "2026-01-01"},
    )
    assert r.status_code == 400
