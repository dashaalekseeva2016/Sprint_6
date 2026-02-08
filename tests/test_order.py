import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.test_data import TestData


class TestOrder:
    @allure.description("Проверка успешного заказа самоката")
    @allure.title("Заказ через верхнюю кнопку с данными {user_data}")
    @pytest.mark.parametrize(
        "user_data, order_button",
        [
            (TestData.USER_1, "top"),
            (TestData.USER_2, "bottom")
        ],
        ids=["User1 через верхнюю кнопку", "User2 через нижнюю кнопку"]
    )
    def test_order_scooter_success(self, driver, user_data, order_button):
       
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        if order_button == "top":
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()
        
        order_page.order_first_step(user_data)
        order_page.order_second_step(user_data)
        order_page.confirm_order()
        order_page.get_order_status()
        
        assert order_page.get_order_status()