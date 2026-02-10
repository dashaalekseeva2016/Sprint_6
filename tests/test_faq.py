import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from pages.faq_page import FAQPage
from data.faq_data import QuestionsTestData


class TestFAQ:
    @allure.description("Проверка ответов на вопросы раздела FAQ")
    @allure.title("Проверка соответствия текста вопроса тексту ответа раздела FAQ")
    @pytest.mark.parametrize("question_number", [1, 2, 3, 4, 5, 6, 7, 8])
    def test_faq_questions(self, driver, question_number):
        
        faq_page = FAQPage(driver)
        
        question_data = QuestionsTestData.get_by_number(question_number - 1)
        expected_answer = question_data["expected_text"]
        
        faq_page.click_question(question_number)
        
        assert faq_page.is_answer_visible(question_number)
        
        actual_answer = faq_page.get_answer_text(question_number)
        assert actual_answer == expected_answer