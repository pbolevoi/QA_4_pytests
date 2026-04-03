from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class FormPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open(self):
        self.driver.implicitly_wait(3)
        self.driver.get(
            'https://bonigarcia.dev/selenium-webdriver-java/data-types.html')

    def set_value(self, name: str, value: str):
        self.driver.find_element(
            By.XPATH, f'//input[@name="{name}"]').send_keys(value)

    def submit(self):
        self.driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    def get_color(self, name_id: str):
        return self.driver.find_element(By.CSS_SELECTOR, f'#{name_id}').value_of_css_property('color')
