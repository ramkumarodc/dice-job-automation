from src.dice_automation.config import load_config
from src.dice_automation.logger import setup_logger

def main():
    config = load_config()
    logger = setup_logger()

    app_name = config["app"]["name"]

    logger.info("starting %s", app_name)
    logger.info("Configuration loaded")
    logger.info("Application Initialized")

if __name__ == "__main__":
    main()
