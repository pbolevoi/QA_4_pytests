from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver


class CalcPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 11)

    def open(self):
        self.driver.get(
            'https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html')

    def set_delay(self, time='10'):
        self.driver.find_element(By.CSS_SELECTOR, '#delay').clear()
        self.driver.find_element(By.CSS_SELECTOR, '#delay').send_keys(time)

    def result_on_calc(self, term1: int, term2: int, symbol):
        # Принимает только один тест оператора ('+', '-', '÷', 'x')
        self.driver.find_element(By.XPATH, f'//span[text()="{term1}"]').click()
        self.driver.find_element(
            By.XPATH, f'//span[text()="{symbol}"]').click()
        self.driver.find_element(By.XPATH, f'//span[text()="{term2}"]').click()
        self.driver.find_element(By.XPATH, '//span[text()="="]').click()

        self.wait.until(EC.invisibility_of_element(
            (By.CSS_SELECTOR, '#spinner')))
        result = self.driver.find_element(By.CSS_SELECTOR, '.screen').text
        if symbol == '+':
            res_of_num = term1 + term2
        if symbol == '-':
            res_of_num = term1 - term2
        if symbol == '÷':
            res_of_num = term1 // term2
        if symbol == 'x':
            res_of_num = term1 * term2
        assert result == str(res_of_num)
