from loguru import logger
import sys

# Remove default logger
logger.remove()

# Add console logger
logger.add(
    sys.stdout,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    level="INFO"
)

def get_logger():
    return logger
