# core/logger.py
# Structured logging setup — production-grade dari hari pertama

import structlog

def get_logger(name: str):
    """
    Return a structured logger instance.
    Setiap log entry akan memiliki konteks: nama modul, timestamp, level.
    """
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.dev.ConsoleRenderer()  # Ganti ke JSONRenderer saat deploy
        ]
    )
    return structlog.get_logger(name)