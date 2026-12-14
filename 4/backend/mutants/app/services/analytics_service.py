"""Бизнес-логика аналитики расходов за произвольный период (FR-05).

Подписка — это регулярный платеж: первое списание происходит в start_date,
последующие — через неделю/месяц/год (по полю period). Аналитика считает
сумму всех списаний активных подписок, попавших в диапазон
[date_from, date_to] (границы включаются).
"""
import calendar
from datetime import date, timedelta
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class InvalidDateRangeError(Exception):
    """Некорректный диапазон дат (FR-05 -> 400)."""
mutants_x_add_months__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_add_months__mutmut)
def add_months(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_orig(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_1(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = None
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_2(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 - months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_3(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month + 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_4(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 2 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_5(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = None
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_6(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year - total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_7(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total / 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_8(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 13
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_9(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = None
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_10(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 - 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_11(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total / 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_12(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 13 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_13(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 2
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_14(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = None
    return date(year, month, day)


def x_add_months__mutmut_15(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(None, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_16(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, None)
    return date(year, month, day)


def x_add_months__mutmut_17(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(calendar.monthrange(year, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_18(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, )
    return date(year, month, day)


def x_add_months__mutmut_19(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(None, month)[1])
    return date(year, month, day)


def x_add_months__mutmut_20(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, None)[1])
    return date(year, month, day)


def x_add_months__mutmut_21(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(month)[1])
    return date(year, month, day)


def x_add_months__mutmut_22(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, )[1])
    return date(year, month, day)


def x_add_months__mutmut_23(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[2])
    return date(year, month, day)


def x_add_months__mutmut_24(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(None, month, day)


def x_add_months__mutmut_25(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, None, day)


def x_add_months__mutmut_26(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, None)


def x_add_months__mutmut_27(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(month, day)


def x_add_months__mutmut_28(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, day)


def x_add_months__mutmut_29(d: date, months: int) -> date:
    """Сдвиг даты на months месяцев с "прилипанием" к концу короткого месяца
    (31 января + 1 месяц -> 28/29 февраля)."""
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, )

mutants_x_add_months__mutmut['_mutmut_orig'] = x_add_months__mutmut_orig # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_1'] = x_add_months__mutmut_1 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_2'] = x_add_months__mutmut_2 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_3'] = x_add_months__mutmut_3 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_4'] = x_add_months__mutmut_4 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_5'] = x_add_months__mutmut_5 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_6'] = x_add_months__mutmut_6 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_7'] = x_add_months__mutmut_7 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_8'] = x_add_months__mutmut_8 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_9'] = x_add_months__mutmut_9 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_10'] = x_add_months__mutmut_10 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_11'] = x_add_months__mutmut_11 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_12'] = x_add_months__mutmut_12 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_13'] = x_add_months__mutmut_13 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_14'] = x_add_months__mutmut_14 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_15'] = x_add_months__mutmut_15 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_16'] = x_add_months__mutmut_16 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_17'] = x_add_months__mutmut_17 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_18'] = x_add_months__mutmut_18 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_19'] = x_add_months__mutmut_19 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_20'] = x_add_months__mutmut_20 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_21'] = x_add_months__mutmut_21 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_22'] = x_add_months__mutmut_22 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_23'] = x_add_months__mutmut_23 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_24'] = x_add_months__mutmut_24 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_25'] = x_add_months__mutmut_25 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_26'] = x_add_months__mutmut_26 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_27'] = x_add_months__mutmut_27 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_28'] = x_add_months__mutmut_28 # type: ignore # mutmut generated
mutants_x_add_months__mutmut['x_add_months__mutmut_29'] = x_add_months__mutmut_29 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_next_billing_date__mutmut)
def next_billing_date(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_orig(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_1(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period != "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_2(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "XXweekXX":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_3(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "WEEK":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_4(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current - timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_5(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=None)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_6(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=8)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_7(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period != "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_8(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "XXmonthXX":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_9(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "MONTH":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_10(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(None, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_11(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, None)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_12(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_13(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, )
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_14(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 2)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_15(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period != "year":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_16(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "XXyearXX":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_17(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "YEAR":
        return add_months(current, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_18(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(None, 12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_19(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, None)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_20(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(12)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_21(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, )
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_22(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 13)
    raise ValueError(f"Unknown period: {period}")


def x_next_billing_date__mutmut_23(current: date, period: str) -> date:
    """Дата следующего списания для заданной периодичности."""
    if period == "week":
        return current + timedelta(days=7)
    if period == "month":
        return add_months(current, 1)
    if period == "year":
        return add_months(current, 12)
    raise ValueError(None)

mutants_x_next_billing_date__mutmut['_mutmut_orig'] = x_next_billing_date__mutmut_orig # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_1'] = x_next_billing_date__mutmut_1 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_2'] = x_next_billing_date__mutmut_2 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_3'] = x_next_billing_date__mutmut_3 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_4'] = x_next_billing_date__mutmut_4 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_5'] = x_next_billing_date__mutmut_5 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_6'] = x_next_billing_date__mutmut_6 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_7'] = x_next_billing_date__mutmut_7 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_8'] = x_next_billing_date__mutmut_8 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_9'] = x_next_billing_date__mutmut_9 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_10'] = x_next_billing_date__mutmut_10 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_11'] = x_next_billing_date__mutmut_11 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_12'] = x_next_billing_date__mutmut_12 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_13'] = x_next_billing_date__mutmut_13 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_14'] = x_next_billing_date__mutmut_14 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_15'] = x_next_billing_date__mutmut_15 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_16'] = x_next_billing_date__mutmut_16 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_17'] = x_next_billing_date__mutmut_17 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_18'] = x_next_billing_date__mutmut_18 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_19'] = x_next_billing_date__mutmut_19 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_20'] = x_next_billing_date__mutmut_20 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_21'] = x_next_billing_date__mutmut_21 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_22'] = x_next_billing_date__mutmut_22 # type: ignore # mutmut generated
mutants_x_next_billing_date__mutmut['x_next_billing_date__mutmut_23'] = x_next_billing_date__mutmut_23 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_count_charges_in_range__mutmut)
def count_charges_in_range(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_orig(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_1(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from >= date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_2(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError(None)
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_3(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("XXdate_from must not be greater than date_toXX")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_4(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("DATE_FROM MUST NOT BE GREATER THAN DATE_TO")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_5(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = None
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_6(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 1
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_7(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = None
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_8(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing < date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_9(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing > date_from:
            charges += 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_10(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges = 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_11(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges -= 1
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_12(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 2
        billing = next_billing_date(billing, period)
    return charges


def x_count_charges_in_range__mutmut_13(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = None
    return charges


def x_count_charges_in_range__mutmut_14(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(None, period)
    return charges


def x_count_charges_in_range__mutmut_15(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, None)
    return charges


def x_count_charges_in_range__mutmut_16(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(period)
    return charges


def x_count_charges_in_range__mutmut_17(start_date: date, period: str, date_from: date, date_to: date) -> int:
    """Количество списаний подписки, попадающих в диапазон [date_from, date_to]."""
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    charges = 0
    billing = start_date
    while billing <= date_to:
        if billing >= date_from:
            charges += 1
        billing = next_billing_date(billing, )
    return charges

mutants_x_count_charges_in_range__mutmut['_mutmut_orig'] = x_count_charges_in_range__mutmut_orig # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_1'] = x_count_charges_in_range__mutmut_1 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_2'] = x_count_charges_in_range__mutmut_2 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_3'] = x_count_charges_in_range__mutmut_3 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_4'] = x_count_charges_in_range__mutmut_4 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_5'] = x_count_charges_in_range__mutmut_5 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_6'] = x_count_charges_in_range__mutmut_6 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_7'] = x_count_charges_in_range__mutmut_7 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_8'] = x_count_charges_in_range__mutmut_8 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_9'] = x_count_charges_in_range__mutmut_9 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_10'] = x_count_charges_in_range__mutmut_10 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_11'] = x_count_charges_in_range__mutmut_11 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_12'] = x_count_charges_in_range__mutmut_12 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_13'] = x_count_charges_in_range__mutmut_13 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_14'] = x_count_charges_in_range__mutmut_14 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_15'] = x_count_charges_in_range__mutmut_15 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_16'] = x_count_charges_in_range__mutmut_16 # type: ignore # mutmut generated
mutants_x_count_charges_in_range__mutmut['x_count_charges_in_range__mutmut_17'] = x_count_charges_in_range__mutmut_17 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_calculate_expenses__mutmut)
def calculate_expenses(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_orig(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_1(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from >= date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_2(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError(None)
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_3(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("XXdate_from must not be greater than date_toXX")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_4(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("DATE_FROM MUST NOT BE GREATER THAN DATE_TO")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_5(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = None
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_6(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 1.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_7(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["XXstatusXX"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_8(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["STATUS"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_9(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] == "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_10(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "XXactiveXX":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_11(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "ACTIVE":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_12(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            break
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_13(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = None
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_14(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["XXstart_dateXX"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_15(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["START_DATE"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_16(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = None
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_17(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(None, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_18(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, None, date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_19(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], None, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_20(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, None)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_21(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_22(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_23(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_24(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, )
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_25(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["XXperiodXX"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_26(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["PERIOD"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_27(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total = subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_28(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total -= subscription["amount"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_29(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] / charges
    return round(total, 2)


def x_calculate_expenses__mutmut_30(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["XXamountXX"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_31(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["AMOUNT"] * charges
    return round(total, 2)


def x_calculate_expenses__mutmut_32(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(None, 2)


def x_calculate_expenses__mutmut_33(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, None)


def x_calculate_expenses__mutmut_34(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(2)


def x_calculate_expenses__mutmut_35(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, )


def x_calculate_expenses__mutmut_36(subscriptions: list[dict], date_from: date, date_to: date) -> float:
    """Сумма списаний активных подписок за период [date_from, date_to] (FR-05).

    Подписки в статусах paused и deleted в расчете не участвуют.
    """
    if date_from > date_to:
        raise InvalidDateRangeError("date_from must not be greater than date_to")
    total = 0.0
    for subscription in subscriptions:
        if subscription["status"] != "active":
            continue
        start = subscription["start_date"]
        charges = count_charges_in_range(start, subscription["period"], date_from, date_to)
        total += subscription["amount"] * charges
    return round(total, 3)

mutants_x_calculate_expenses__mutmut['_mutmut_orig'] = x_calculate_expenses__mutmut_orig # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_1'] = x_calculate_expenses__mutmut_1 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_2'] = x_calculate_expenses__mutmut_2 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_3'] = x_calculate_expenses__mutmut_3 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_4'] = x_calculate_expenses__mutmut_4 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_5'] = x_calculate_expenses__mutmut_5 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_6'] = x_calculate_expenses__mutmut_6 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_7'] = x_calculate_expenses__mutmut_7 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_8'] = x_calculate_expenses__mutmut_8 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_9'] = x_calculate_expenses__mutmut_9 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_10'] = x_calculate_expenses__mutmut_10 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_11'] = x_calculate_expenses__mutmut_11 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_12'] = x_calculate_expenses__mutmut_12 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_13'] = x_calculate_expenses__mutmut_13 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_14'] = x_calculate_expenses__mutmut_14 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_15'] = x_calculate_expenses__mutmut_15 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_16'] = x_calculate_expenses__mutmut_16 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_17'] = x_calculate_expenses__mutmut_17 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_18'] = x_calculate_expenses__mutmut_18 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_19'] = x_calculate_expenses__mutmut_19 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_20'] = x_calculate_expenses__mutmut_20 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_21'] = x_calculate_expenses__mutmut_21 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_22'] = x_calculate_expenses__mutmut_22 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_23'] = x_calculate_expenses__mutmut_23 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_24'] = x_calculate_expenses__mutmut_24 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_25'] = x_calculate_expenses__mutmut_25 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_26'] = x_calculate_expenses__mutmut_26 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_27'] = x_calculate_expenses__mutmut_27 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_28'] = x_calculate_expenses__mutmut_28 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_29'] = x_calculate_expenses__mutmut_29 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_30'] = x_calculate_expenses__mutmut_30 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_31'] = x_calculate_expenses__mutmut_31 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_32'] = x_calculate_expenses__mutmut_32 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_33'] = x_calculate_expenses__mutmut_33 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_34'] = x_calculate_expenses__mutmut_34 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_35'] = x_calculate_expenses__mutmut_35 # type: ignore # mutmut generated
mutants_x_calculate_expenses__mutmut['x_calculate_expenses__mutmut_36'] = x_calculate_expenses__mutmut_36 # type: ignore # mutmut generated
