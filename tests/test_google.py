from selenium import webdriver
from utilities.logger import logger

def test_google():

    logger.info("Launching browser")

    driver = webdriver.Chrome()

    logger.info("Opening Google")

    driver.get("https://www.google.com")

    logger.info("Checking title")

    assert "Google" in driver.title

    logger.info("Test Passed")

    driver.quit()