"""Бизнес-логика управления подписками (FR-03, FR-04, NFR-04)."""

VALID_PERIODS = ("week", "month", "year")
MANAGEABLE_STATUSES = ("active", "paused")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class InvalidPeriodError(Exception):
    """Недопустимый период подписки (FR-03 -> 400)."""


class InvalidStatusError(Exception):
    """Недопустимый целевой статус (-> 400)."""


class SubscriptionNotFoundError(Exception):
    """Подписка не найдена у текущего пользователя (-> 404)."""
mutants_x_create_subscription__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_create_subscription__mutmut)
def create_subscription(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_orig(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_1(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_2(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            None
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_3(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(None)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_4(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {'XX, XX'.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_5(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = None
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_6(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "XXidXX": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_7(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "ID": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_8(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "XXuser_idXX": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_9(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "USER_ID": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_10(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "XXtitleXX": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_11(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "TITLE": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_12(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "XXamountXX": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_13(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "AMOUNT": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_14(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "XXperiodXX": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_15(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "PERIOD": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_16(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "XXstart_dateXX": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_17(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "START_DATE": start_date,
        "status": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_18(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "XXstatusXX": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_19(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "STATUS": "active",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_20(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "XXactiveXX",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_21(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "ACTIVE",
    }
    return store.add_subscription(subscription)


def x_create_subscription__mutmut_22(
    store,
    user_id: int,
    title: str,
    amount: float,
    period: str,
    start_date,
) -> dict:
    """Создание подписки. Период строго week/month/year (FR-03), статус — active."""
    if period not in VALID_PERIODS:
        raise InvalidPeriodError(
            f"Invalid period. Allowed: {', '.join(VALID_PERIODS)}"
        )
    subscription = {
        "id": store.next_subscription_id(),
        "user_id": user_id,
        "title": title,
        "amount": amount,
        "period": period,
        "start_date": start_date,
        "status": "active",
    }
    return store.add_subscription(None)

mutants_x_create_subscription__mutmut['_mutmut_orig'] = x_create_subscription__mutmut_orig # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_1'] = x_create_subscription__mutmut_1 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_2'] = x_create_subscription__mutmut_2 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_3'] = x_create_subscription__mutmut_3 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_4'] = x_create_subscription__mutmut_4 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_5'] = x_create_subscription__mutmut_5 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_6'] = x_create_subscription__mutmut_6 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_7'] = x_create_subscription__mutmut_7 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_8'] = x_create_subscription__mutmut_8 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_9'] = x_create_subscription__mutmut_9 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_10'] = x_create_subscription__mutmut_10 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_11'] = x_create_subscription__mutmut_11 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_12'] = x_create_subscription__mutmut_12 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_13'] = x_create_subscription__mutmut_13 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_14'] = x_create_subscription__mutmut_14 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_15'] = x_create_subscription__mutmut_15 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_16'] = x_create_subscription__mutmut_16 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_17'] = x_create_subscription__mutmut_17 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_18'] = x_create_subscription__mutmut_18 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_19'] = x_create_subscription__mutmut_19 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_20'] = x_create_subscription__mutmut_20 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_21'] = x_create_subscription__mutmut_21 # type: ignore # mutmut generated
mutants_x_create_subscription__mutmut['x_create_subscription__mutmut_22'] = x_create_subscription__mutmut_22 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_list_subscriptions__mutmut)
def list_subscriptions(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["status"] != "deleted"
    ]


def x_list_subscriptions__mutmut_orig(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["status"] != "deleted"
    ]


def x_list_subscriptions__mutmut_1(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(None) if s["status"] != "deleted"
    ]


def x_list_subscriptions__mutmut_2(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["XXstatusXX"] != "deleted"
    ]


def x_list_subscriptions__mutmut_3(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["STATUS"] != "deleted"
    ]


def x_list_subscriptions__mutmut_4(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["status"] == "deleted"
    ]


def x_list_subscriptions__mutmut_5(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["status"] != "XXdeletedXX"
    ]


def x_list_subscriptions__mutmut_6(store, user_id: int) -> list[dict]:
    """Список подписок пользователя без удаленных (FR-04)."""
    return [
        s for s in store.subscriptions_for_user(user_id) if s["status"] != "DELETED"
    ]

mutants_x_list_subscriptions__mutmut['_mutmut_orig'] = x_list_subscriptions__mutmut_orig # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_1'] = x_list_subscriptions__mutmut_1 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_2'] = x_list_subscriptions__mutmut_2 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_3'] = x_list_subscriptions__mutmut_3 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_4'] = x_list_subscriptions__mutmut_4 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_5'] = x_list_subscriptions__mutmut_5 # type: ignore # mutmut generated
mutants_x_list_subscriptions__mutmut['x_list_subscriptions__mutmut_6'] = x_list_subscriptions__mutmut_6 # type: ignore # mutmut generated
mutants_x_update_status__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_update_status__mutmut)
def update_status(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_orig(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_1(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_2(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            None
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_3(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(None)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_4(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {'XX, XX'.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_5(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = None
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_6(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(None, user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_7(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, None, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_8(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, None)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_9(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(user_id, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_10(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, subscription_id)
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_11(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, )
    subscription["status"] = new_status
    return subscription


def x_update_status__mutmut_12(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = None
    return subscription


def x_update_status__mutmut_13(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["XXstatusXX"] = new_status
    return subscription


def x_update_status__mutmut_14(store, user_id: int, subscription_id: int, new_status: str) -> dict:
    """Перевод подписки между статусами active и paused."""
    if new_status not in MANAGEABLE_STATUSES:
        raise InvalidStatusError(
            f"Invalid status. Allowed: {', '.join(MANAGEABLE_STATUSES)}"
        )
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["STATUS"] = new_status
    return subscription

mutants_x_update_status__mutmut['_mutmut_orig'] = x_update_status__mutmut_orig # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_1'] = x_update_status__mutmut_1 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_2'] = x_update_status__mutmut_2 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_3'] = x_update_status__mutmut_3 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_4'] = x_update_status__mutmut_4 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_5'] = x_update_status__mutmut_5 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_6'] = x_update_status__mutmut_6 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_7'] = x_update_status__mutmut_7 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_8'] = x_update_status__mutmut_8 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_9'] = x_update_status__mutmut_9 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_10'] = x_update_status__mutmut_10 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_11'] = x_update_status__mutmut_11 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_12'] = x_update_status__mutmut_12 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_13'] = x_update_status__mutmut_13 # type: ignore # mutmut generated
mutants_x_update_status__mutmut['x_update_status__mutmut_14'] = x_update_status__mutmut_14 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_soft_delete__mutmut)
def soft_delete(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_orig(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_1(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = None
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_2(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(None, user_id, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_3(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, None, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_4(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, None)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_5(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(user_id, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_6(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, subscription_id)
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_7(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, )
    subscription["status"] = "deleted"
    return subscription


def x_soft_delete__mutmut_8(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = None
    return subscription


def x_soft_delete__mutmut_9(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["XXstatusXX"] = "deleted"
    return subscription


def x_soft_delete__mutmut_10(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["STATUS"] = "deleted"
    return subscription


def x_soft_delete__mutmut_11(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = "XXdeletedXX"
    return subscription


def x_soft_delete__mutmut_12(store, user_id: int, subscription_id: int) -> dict:
    """Мягкое удаление (FR-04): запись остается в БД со статусом deleted."""
    subscription = _get_owned_subscription(store, user_id, subscription_id)
    subscription["status"] = "DELETED"
    return subscription

mutants_x_soft_delete__mutmut['_mutmut_orig'] = x_soft_delete__mutmut_orig # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_1'] = x_soft_delete__mutmut_1 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_2'] = x_soft_delete__mutmut_2 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_3'] = x_soft_delete__mutmut_3 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_4'] = x_soft_delete__mutmut_4 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_5'] = x_soft_delete__mutmut_5 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_6'] = x_soft_delete__mutmut_6 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_7'] = x_soft_delete__mutmut_7 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_8'] = x_soft_delete__mutmut_8 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_9'] = x_soft_delete__mutmut_9 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_10'] = x_soft_delete__mutmut_10 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_11'] = x_soft_delete__mutmut_11 # type: ignore # mutmut generated
mutants_x_soft_delete__mutmut['x_soft_delete__mutmut_12'] = x_soft_delete__mutmut_12 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__get_owned_subscription__mutmut)
def _get_owned_subscription(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_orig(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_1(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = None
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_2(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(None)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_3(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None and subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_4(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is not None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_5(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["XXuser_idXX"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_6(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["USER_ID"] != user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_7(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] == user_id:
        raise SubscriptionNotFoundError("Subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_8(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError(None)
    return subscription


def x__get_owned_subscription__mutmut_9(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("XXSubscription not foundXX")
    return subscription


def x__get_owned_subscription__mutmut_10(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("subscription not found")
    return subscription


def x__get_owned_subscription__mutmut_11(store, user_id: int, subscription_id: int) -> dict:
    """Подписка должна существовать и принадлежать текущему пользователю (NFR-04)."""
    subscription = store.get_subscription(subscription_id)
    if subscription is None or subscription["user_id"] != user_id:
        raise SubscriptionNotFoundError("SUBSCRIPTION NOT FOUND")
    return subscription

mutants_x__get_owned_subscription__mutmut['_mutmut_orig'] = x__get_owned_subscription__mutmut_orig # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_1'] = x__get_owned_subscription__mutmut_1 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_2'] = x__get_owned_subscription__mutmut_2 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_3'] = x__get_owned_subscription__mutmut_3 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_4'] = x__get_owned_subscription__mutmut_4 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_5'] = x__get_owned_subscription__mutmut_5 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_6'] = x__get_owned_subscription__mutmut_6 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_7'] = x__get_owned_subscription__mutmut_7 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_8'] = x__get_owned_subscription__mutmut_8 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_9'] = x__get_owned_subscription__mutmut_9 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_10'] = x__get_owned_subscription__mutmut_10 # type: ignore # mutmut generated
mutants_x__get_owned_subscription__mutmut['x__get_owned_subscription__mutmut_11'] = x__get_owned_subscription__mutmut_11 # type: ignore # mutmut generated
