from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH,"//a[@href='/' and .//p[text()='Конструктор']]")
    FEED_BUTTON = (By.XPATH,"//a[@href='/feed' and .//p[text()='Лента Заказов']]")
    PROFILE_BUTTON = (By.XPATH,"//a[@href='/account' and .//p[text()='Личный Кабинет']]")
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH,"//button[text()='Войти в аккаунт']")
    ORDER_BUTTON = (By.XPATH,"//button[text()='Оформить заказ']")
    INGREDIENT_CARD_BY_NAME = (By.XPATH,"//p[text()='{name}']/ancestor::a")
    INGREDIENT_COUNTER_BY_NAME = (By.XPATH,"//p[text()='{name}']/ancestor::a//*[contains(@class, 'counter_counter__num')]")
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (
    By.XPATH,
    "//section[contains(@class, 'Modal_modal_opened')]"
    "//button[contains(@class, 'Modal_modal__close')]"
    )
    ORDER_MODAL_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
        "//h2[contains(@class, 'text_type_digits-large')]")
    BUN_DROP_ZONE = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    