from loguru import logger 

def handle_exception(exc):
    logger.error(f"Exception occurred: {exc}") 