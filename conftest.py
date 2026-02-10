import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture(scope='function')
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get("https://qa-scooter.praktikum-services.ru/")
    yield driver
    driver.quit()

def close_cookie_banner(driver, timeout =10):
    try:
        cookie_button = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'да все привыкли')]")))
        cookie_button.click()
        
    except:
        pass

@pytest.fixture(autouse=True)
def cookie_cleanup(driver):
    yield
    close_cookie_banner(driver)

  