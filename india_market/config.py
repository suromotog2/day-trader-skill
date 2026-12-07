from datetime import time
from zoneinfo import ZoneInfo

TIMEZONE = ZoneInfo("Asia/Kolkata")
CURRENCY = "INR"

MARKET_OPEN = time(9, 15)
MARKET_CLOSE = time(15, 30)

DEFAULT_RISK_PERCENT = 0.5
MAX_RISK_PERCENT = 1.0
DAILY_LOSS_LIMIT_R = 2
MAX_OPEN_POSITIONS = 3
MIN_RISK_REWARD = 2.0
