import os


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))
    RETRY_COUNT = int(os.getenv("RETRY_COUNT", "3"))
    DEFAULT_BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
