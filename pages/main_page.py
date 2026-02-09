import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

    @allure.step("Клик на кнопку Заказать(верх)")
    def click_order_button_top(self):
        self.scroll_to_element(MainPageLocators.TOP_ORDER_BUTTON)
        self.wait_for_element(MainPageLocators.TOP_ORDER_BUTTON)
        self.click_on_element(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Клик на кнопку Заказать(низ)")
    def click_order_button_bottom(self):
        self.scroll_to_element_and_click(MainPageLocators.BOTTOM_ORDER_BUTTON)
    
    @allure.step("Кликнуть на кнопку заказать")
    def click_order_button(self, button_type="top"):
        if button_type == "top":
            self.click_order_button_top()
        elif button_type == "bottom":
            self.click_order_button_bottom()
        else:
            raise ValueError(f"Неизвестный тип кнопки: {button_type}")
    
    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])
    
    @allure.step("Проверить, что мы на главной странице")
    def is_main_page(self):
        return "qa-scooter" in self.driver.current_url
    
    @allure.step("Переход по клику на логотип Яндекс")
    def click_yandex_logo(self):
        self.scroll_to_element_and_click(MainPageLocators.YANDEX_LOGO)

        

