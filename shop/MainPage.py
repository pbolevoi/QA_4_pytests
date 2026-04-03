from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class MainPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def open(self):
        self.driver.get('https://www.saucedemo.com/')

    def open_cart(self):
        self.driver.find_element(
            By.CSS_SELECTOR, '#shopping_cart_container').click()

    def checkout_in_cart(self):
        self.driver.find_element(By.CSS_SELECTOR, '#checkout').click()
