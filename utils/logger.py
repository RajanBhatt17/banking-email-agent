from loguru import logger


logger.add(
    "logs/banking_agent.log",
    rotation="10 MB",
    retention="30 days"
)

audit_logger = logger