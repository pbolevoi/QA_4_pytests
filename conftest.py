from selenium import webdriver
import pytest


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    browser.implicitly_wait(10)
    yield browser
    if browser != None:
        browser.quit()
