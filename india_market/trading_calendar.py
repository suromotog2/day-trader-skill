from datetime import date, datetime, time
from .config import TIMEZONE, MARKET_OPEN, MARKET_CLOSE


def now_ist():
    return datetime.now(TIMEZONE)


def is_trading_session(
    when: datetime | None = None,
    holidays: set[date] | None = None,
) -> bool:
    when = when or now_ist()
    when = when.astimezone(TIMEZONE)
    holidays = holidays or set()

    return (
        when.weekday() < 5
        and when.date() not in holidays
        and MARKET_OPEN <= when.time().replace(tzinfo=None) < MARKET_CLOSE
    )
