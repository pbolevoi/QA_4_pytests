from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from CheckoutStatus import CheckoutStatus


class FinalPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def get_total_price(self):
        total = self.driver.find_element(
            By.CSS_SELECTOR, 'div[data-test="total-label"]').text
        return total

    def count_cart_item_list(self) -> list:
        return self.driver.find_elements(By.CSS_SELECTOR, '.cart_item')

    def click_finish(self):
        self.driver.find_element(By.CSS_SELECTOR, '#finish').click()
        return CheckoutStatus(self.driver)
