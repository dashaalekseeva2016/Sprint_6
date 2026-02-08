import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class BasePage():
    def __init__(self, driver):
        self.driver = driver
        self.driver.maximize_window()

    @property
    def url(self):
        return self.driver.current_url
    
    @allure.step("Ожидание элемента")
    def wait_for_element(self, locator, timeout =10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Скролл до элемента")
    def scroll_to_element(self, locator, timeout =10):
        element = self.wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    @allure.step("Ожидание кликабельности элемента")
    def wait_until_clickable(self, locator, timeout =10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator, timeout =10):
        element = self.wait_for_element(locator, timeout)
        self.wait_until_clickable
        element.click()

    @allure.step("Ввести текст")
    def send_keys_to_input(self, locator, keys, timeout =10):
        element = self.wait_for_element(locator, timeout)
        element.clear
        element.send_keys(keys)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator, timeout =10):
        element = self.wait_for_element(locator, timeout)
        return element.text
    
    @allure.step("Проверка наличия текста у атрибута элемента")
    def wait_for_attribute(self, locator, attribute, value, timeout =10):
        return WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element_attribute(locator, attribute, value))
    
    @allure.step("Элемент отсутствует на странице")
    def is_element_not_present(self, locator, timeout =10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return False
        except:
            return True
        
    @allure.step("Закрыть cookie баннер")
    def close_cookie_banner(self):
        try:
            cookie_button = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'да все привыкли')]")))
            self.driver.execute_script("arguments[0].click();", cookie_button)
            time.sleep(0.3)
            return True
        except:
            return False
        