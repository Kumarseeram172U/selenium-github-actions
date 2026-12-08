from selenium import webdriver
from utilities.logger import logger

def test_google():

    logger.info("Test Started")

    driver = webdriver.Chrome()

    logger.info("Browser Launched")

    driver.get("https://www.google.com")

    logger.info("Google Opened")

    title = driver.title

    logger.info(f"Page title is: {title}")

    assert "Google" in title

    logger.info("Assertion Passed")

    driver.quit()

    logger.info("Browser Closed")