from selenium.webdriver.common.by import By


class ProfilePageLocators:
    HISTORY_LINK = (By.XPATH, "//a[@href='/account/order-history']")
    ORDER_BY_NUMBER = (By.XPATH, "//*[contains(text(), '{number}')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
