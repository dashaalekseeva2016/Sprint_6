import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.faq_section_locators import FAQSectionLocators
from data.faq_data import QuestionsTestData

class FAQPage(BasePage):
    @allure.step("Кликнуть на вопрос")
    def click_question(self, question_number=None):

        if question_number is not None:
            question_data = QuestionsTestData.get_by_number(question_number - 1)
            button_locator = question_data["button_locator"]
        else:
            button_locator = FAQSectionLocators.QUESTION_BUTTON
        
        self.scroll_to_element_and_click(button_locator)

    @allure.step("Получить тест ответа на вопрос")
    def get_answer_text(self, question_number=None):
        if question_number is not None:
            question_data = QuestionsTestData.get_by_number(question_number - 1)
            answer_locator = question_data["answer_locator"]
        else:
            answer_locator = FAQSectionLocators.QUESTION_ANSWER
        
        answer_element = self.wait_for_element(answer_locator)
        return answer_element.text

    
    @allure.step("Проверка видимости ответа")
    def is_answer_visible(self, question_number=None):
        if question_number is not None:
            question_data = QuestionsTestData.get_by_number(question_number - 1)
            answer_locator = question_data["answer_locator"]
        else:
            answer_locator = FAQSectionLocators.QUESTION_ANSWER
        
        answer_element = self.wait_for_element(answer_locator)
        return answer_element.is_displayed()
    
    