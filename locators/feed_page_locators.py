from selenium.webdriver.common.by import By


class FeedPageLocators:
    ORDER_CARD_BY_NUMBER = (
    By.XPATH,
    "//ul[contains(@class, 'OrderFeed_list')]"
    "//li[.//p[contains(., '{number}')]]")
    ORDER_IN_WORK_BY_NUMBER = (
        By.XPATH,
        "//p[normalize-space()='В работе:']"
        "/following-sibling::ul[1]"
        "//li[contains(normalize-space(.), '{number}')]"
    )
    TOTAL_DONE = (By.XPATH,
    "//p[normalize-space()='Выполнено за все время:']"
    "/following-sibling::p[1]"
    )
    TODAY_DONE = (By.XPATH, 
    "//p[text()='Выполнено за сегодня:']"
    "/following-sibling::p[1]"
    )
    FIRST_ORDER_CARD = (By.XPATH,
        "(//ul[contains(@class, 'OrderFeed_list')]"
        "//li[contains(@class, 'OrderHistory_listItem')])[1]"
    )
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal') and .//h2[contains(@class, 'text_type_main-medium')]]")
    