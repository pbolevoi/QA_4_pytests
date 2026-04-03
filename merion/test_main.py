from selenium import webdriver
from selenium.webdriver.common.by import By


def test_merion_button(subject='Marion'):
    driver = webdriver.Firefox()
    driver.implicitly_wait(3)
    driver.get('http://uitestingplayground.com/textinput')
    driver.find_element(By.CSS_SELECTOR, '.form-control').send_keys(subject)
    driver.find_element(By.CSS_SELECTOR, '#updatingButton').click()
    updat_button = driver.find_element(By.CSS_SELECTOR, '#updatingButton').text
    driver.quit()
    assert updat_button == subject
