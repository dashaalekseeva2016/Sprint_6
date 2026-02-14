import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data.test_faq_data import FAQ_QUESTIONS_DATA
class QuestionsTestData:
   
    @classmethod
    def get_all_data(cls):
        return FAQ_QUESTIONS_DATA
    
    @classmethod
    def get_by_key(cls, key):
        for item in FAQ_QUESTIONS_DATA:
            if item["key"] == key:
                return item
        raise ValueError(f"Данные для ключа {key} не найдены")
    
    @classmethod
    def get_by_number(cls, number):
        for item in FAQ_QUESTIONS_DATA:
            if item["number"] == number:
                return item
        raise ValueError(f"Данные для номера {number} не найдены")


# Для обратной совместимости
QUESTIONS_DATA = FAQ_QUESTIONS_DATA