import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.faq_section_locators import FAQSectionLocators

class FAQPage(BasePage):
    @allure.step("Кликнуть на вопрос 1")
    def click_question_1(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_1_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_1_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_1_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 1")
    def get_answer_1_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_1_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 1")
    def is_answer_1_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_1_ANSWER)
        return answer_element.is_displayed()
    
    @allure.step("Кликнуть на вопрос 2")
    def click_question_2(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_2_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_2_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_2_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 2")
    def get_answer_2_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_2_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 2")
    def is_answer_2_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_2_ANSWER)
        return answer_element.is_displayed()
    
    @allure.step("Кликнуть на вопрос 3")
    def click_question_3(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_3_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_3_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_3_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 3")
    def get_answer_3_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_3_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 3")
    def is_answer_3_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_3_ANSWER)
        return answer_element.is_displayed()
    

    @allure.step("Кликнуть на вопрос 4")
    def click_question_4(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_4_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_4_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_4_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 4")
    def get_answer_4_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_4_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 4")
    def is_answer_4_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_4_ANSWER)
        return answer_element.is_displayed()
    

    @allure.step("Кликнуть на вопрос 5")
    def click_question_5(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_5_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_5_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_5_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 5")
    def get_answer_5_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_5_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 5")
    def is_answer_5_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_5_ANSWER)
        return answer_element.is_displayed()
    

    @allure.step("Кликнуть на вопрос 6")
    def click_question_6(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_6_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_6_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_6_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 6")
    def get_answer_6_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_6_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 6")
    def is_answer_6_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_6_ANSWER)
        return answer_element.is_displayed()
    

    @allure.step("Кликнуть на вопрос 7")
    def click_question_7(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_7_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_7_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_7_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 7")
    def get_answer_7_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_7_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 7")
    def is_answer_7_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_7_ANSWER)
        return answer_element.is_displayed()
    

    @allure.step("Кликнуть на вопрос 8")
    def click_question_8(self):
        self.scroll_to_element(FAQSectionLocators.QUESTION_8_BUTTON)
        self.wait_until_clickable(FAQSectionLocators.QUESTION_8_BUTTON)
        self.click_on_element(FAQSectionLocators.QUESTION_8_BUTTON)
    
    @allure.step("Получить тест ответа на вопрос 8")
    def get_answer_8_text(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_8_ANSWER)
        return answer_element.text
    
    @allure.step("Проверка видимости ответа 8")
    def is_answer_8_visible(self):
        answer_element = self.wait_for_element(FAQSectionLocators.QUESTION_8_ANSWER)
        return answer_element.is_displayed()