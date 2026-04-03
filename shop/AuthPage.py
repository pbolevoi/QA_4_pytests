from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class AuthPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def send_login_and_password(self, login='standard_user'):
        self.driver.find_element(
            By.CSS_SELECTOR, '#user-name').send_keys(login)
        self.driver.find_element(
            By.CSS_SELECTOR, '#password').send_keys('secret_sauce')
        self.driver.find_element(By.CSS_SELECTOR, '#login-button').click()
