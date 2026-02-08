import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from pages.faq_page import FAQPage
from data.faq_data import QuestionsTestData


class TestFAQ:
    @allure.description("Проверка ответов на вопросы раздела FAQ")
    @allure.title("Проверка вопроса о стоимости и оплате")
    def test_question_cost_and_payment(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_1()
        assert faq_page.is_answer_1_visible()
    
        actual_text = faq_page.get_answer_1_text()
        question_data = QuestionsTestData.get_by_number(0)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text
    
    @allure.title("Проверка вопроса о нескольких самокатах")
    def test_question_multiple_scooters(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_2()
        assert faq_page.is_answer_2_visible()
    
        actual_text = faq_page.get_answer_2_text()
        question_data = QuestionsTestData.get_by_number(1)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text


    @allure.title("Проверка вопроса о времени аренды")
    def test_question_rental_time(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_3()
        assert faq_page.is_answer_3_visible()
    
        actual_text = faq_page.get_answer_3_text()
        question_data = QuestionsTestData.get_by_number(2)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text


    @allure.title("Проверка вопроса о заказе на сегодня")
    def test_question_order_today(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_4()
        assert faq_page.is_answer_4_visible()
    
        actual_text = faq_page.get_answer_4_text()
        question_data = QuestionsTestData.get_by_number(3)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text

    @allure.title("Проверка вопроса о продлении заказа")
    def test_question_extend_order(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_5()
        assert faq_page.is_answer_5_visible()
    
        actual_text = faq_page.get_answer_5_text()
        question_data = QuestionsTestData.get_by_number(4)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text
           

    @allure.title("Проверка вопроса о зарядке")
    def test_question_charging(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_6()
        assert faq_page.is_answer_6_visible()
    
        actual_text = faq_page.get_answer_6_text()
        question_data = QuestionsTestData.get_by_number(5)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text


    @allure.title("Проверка вопроса об отмене заказа")
    def test_question_cancel_order(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_7()
        assert faq_page.is_answer_7_visible()
    
        actual_text = faq_page.get_answer_7_text()
        question_data = QuestionsTestData.get_by_number(6)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text

    
    @allure.title("Проверка вопроса о доставке за МКАД")
    def test_question_delivery_outside(self, driver):
        faq_page = FAQPage(driver) 
        
        faq_page.click_question_8()
        assert faq_page.is_answer_8_visible()
    
        actual_text = faq_page.get_answer_8_text()
        question_data = QuestionsTestData.get_by_number(7)
        expected_text = question_data["expected_text"]
    
        assert actual_text == expected_text