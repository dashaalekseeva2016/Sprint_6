import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from locators.main_page_locators import MainPageLocators

class OrderPage(BasePage):
    @allure.step("Заполнить первую форму заказа")
    def order_first_step(self, user_data):
        self.close_cookie_banner()
        self.wait_for_element(OrderPageLocators.NAME)
        self.send_keys_to_input(OrderPageLocators.NAME, user_data["name"])
        self.send_keys_to_input(OrderPageLocators.SURNAME, user_data["surname"])
        self.send_keys_to_input(OrderPageLocators.ADDRESS, user_data["address"])
        self.click_on_element(OrderPageLocators.METRO)
        metro_option = (By.XPATH, f".//div[text()='{user_data['metro']}']")
        self.click_on_element(metro_option)
        self.send_keys_to_input(OrderPageLocators.PHONE, user_data["phone"])
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить вторую часть формы заказа")
    def order_second_step(self, user_data):
        self.wait_for_element(OrderPageLocators.DATE)
        self.send_keys_to_input(OrderPageLocators.DATE, user_data["date"])
        self.click_on_element(OrderPageLocators.ABOUT_RENT)
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD)
        period_option = (By.XPATH, f".//div[text()='{user_data['rental_period']}']")
        self.click_on_element(period_option)
        if user_data["color"] == "black":
            self.click_on_element(OrderPageLocators.BLACK_CHECKBOX)
        else:
            self.click_on_element(OrderPageLocators.GREY_CHECKBOX)
        self.send_keys_to_input(OrderPageLocators.COMMENT, user_data["comment"])
        self.click_on_element(OrderPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Подтверждение заказа")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.BUTTON_YES)

    @allure.step("Получение подтверждения заказа")
    def get_order_status(self):
        element = self.wait_for_element(OrderPageLocators.GET_ORDER_STATUS)
        return element.text

    @allure.step("Клик на логотип Самокат")
    def click_scooter_logo(self):
        self.scroll_to_element_and_click(MainPageLocators.SCOOTER_LOGO)
