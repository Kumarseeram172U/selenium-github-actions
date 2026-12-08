from selenium import webdriver

def test_google():

    driver = webdriver.Chrome()

    driver.get("https://www.google.com")

    assert "Yahoo" in driver.title

    driver.quit()