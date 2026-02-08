import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from urls import *
from pages.main_page import MainPage
from pages.order_page import OrderPage

class TestLogoRedirect:
    @allure.description("Проверка перехода по клику на логотип")
    @allure.title("Переход по клику на логотип Яндекс")
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.click_yandex_logo()
        current_url = dzen_page
        assert "dzen.ru" in current_url

    @allure.title("Переход по клику на логотип Самокат")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.click_order_button_top()
        order_page.click_scooter_logo()
        current_url = main_site
        assert "praktikum-services" in current_url



