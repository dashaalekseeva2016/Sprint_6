from selenium.webdriver.common.by import By

class OrderPageLocators():

    #заголовки формы заказа
    ORDER_TITLE = ORDER_TITLE = (By.XPATH, "//div[text()='Для кого самокат']")
    ABOUT_RENT = (By.XPATH, "//div[contains(text(), 'Про аренду')]")
    ORDER_CONFIRMATION = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ?')]")
    ORDER_SUCCESS = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ')]")

    #поля для ввода формы заказа
    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_DROPDOWN = (By.CLASS_NAME, "select-search__select")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")

    DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.XPATH, "//div[contains(text(), '* Срок аренды')]")
    RENTAL_DROPDOWN = (By.CLASS_NAME, "Dropdown-menu")
    RENTAL_DROPDOWN_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and text()='{}']")
    RENTAL_1 = (By.XPATH, "//div[contains(text(), 'сутки')]")
    RENTAL_3 = (By.XPATH, "//div[contains(text(), 'трое суток')]")
    BLACK_CHECKBOX = (By.ID, "black")
    GREY_CHECKBOX = (By.ID, "grey")
    COMMENT = ((By.XPATH, "//input[@placeholder='Комментарий для курьера']"))

    #кнопка "Далее"
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    BOTTOM_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM']")#нижняя кнопка "Заказать"
    BUTTON_YES = (By.XPATH, "//button[text()='Да']")
    GET_ORDER_STATUS = (By.XPATH, "//button[text()='Посмотреть статус']")
    CANCEL_ORDER = (By.XPATH, "//button[text()='Отменить заказ']")