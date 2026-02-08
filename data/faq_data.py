import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from locators.faq_section_locators import FAQSectionLocators
class QuestionsTestData:
    QUESTIONS_DATA = [
        {
            "key": "question_1",
            "number": 0,
            "name": "Сколько это стоит? И как оплатить?",
            "expected_text": "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
            "button_locator": FAQSectionLocators.QUESTION_1_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_1_ANSWER
        },
        {
            "key": "question_2",
            "number": 1,
            "name": "Хочу сразу несколько самокатов! Так можно?",
            "expected_text": "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
            "button_locator": FAQSectionLocators.QUESTION_2_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_2_ANSWER
        },
        {
            "key": "question_3",
            "number": 2,
            "name": "Как рассчитывается время аренды?",
            "expected_text": "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
            "button_locator": FAQSectionLocators.QUESTION_3_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_3_ANSWER
        },
        {
            "key": "question_4",
            "number": 3,
            "name": "Можно ли заказать самокат прямо на сегодня?",
            "expected_text": "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
            "button_locator": FAQSectionLocators.QUESTION_4_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_4_ANSWER
        },
        {
            "key": "question_5",
            "number": 4,
            "name": "Можно ли продлить заказ или вернуть самокат раньше?",
            "expected_text": "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
            "button_locator": FAQSectionLocators.QUESTION_5_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_5_ANSWER
        },
        {
            "key": "question_6",
            "number": 5,
            "name": "Вы привозите зарядку вместе с самокатом?",
            "expected_text": "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
            "button_locator": FAQSectionLocators.QUESTION_6_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_6_ANSWER
        },
        {
            "key": "question_7",
            "number": 6,
            "name": "Можно ли отменить заказ?",
            "expected_text": "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
            "button_locator": FAQSectionLocators.QUESTION_7_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_7_ANSWER
        },
        {
            "key": "question_8",
            "number": 7,
            "name": "Я живу за МКАДом, привезёте?",
            "expected_text": "Да, обязательно. Всем самокатов! И Москве, и Московской области.",
            "button_locator": FAQSectionLocators.QUESTION_8_BUTTON,
            "answer_locator": FAQSectionLocators.QUESTION_8_ANSWER
        }
    ]

    @classmethod
    def get_all_data(cls):
        return cls.QUESTIONS_DATA
    
    @classmethod
    def get_by_key(cls, key):
        for item in cls.QUESTIONS_DATA:
            if item["key"] == key:
                return item
        raise ValueError(f"Данные для ключа {key} не найдены")
    
    @classmethod
    def get_by_number(cls, number):
        for item in cls.QUESTIONS_DATA:
            if item["number"] == number:
                return item
        raise ValueError(f"Данные для номера {number} не найдены")


# Для обратной совместимости
QUESTIONS_DATA = QuestionsTestData.QUESTIONS_DATA