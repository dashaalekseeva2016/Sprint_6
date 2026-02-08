

from selenium.webdriver.common.by import By

class MainPageLocators():

    TOP_ORDER_BUTTON = (By.XPATH, ".//button[@class='Button_Button__ra12g']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM']")
    YANDEX_LOGO = (By.XPATH, "//img[@alt='Yandex']")
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']")
    COOKIES = (By.XPATH, "//button[@class='App_CookieButton__3cvqF']")