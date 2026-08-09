from selenium.webdriver.common.by import By


class PasswordRecoveryLocators:
    EMAIL_INPUT = (By.NAME, "name")
    RECOVERY_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_INPUT = (
    By.XPATH,
    "//label[normalize-space()='Пароль']"
    "/following-sibling::input"
    )
    SHOW_HIDE_PASSWORD_BUTTON = (
    By.XPATH,
    "//label[normalize-space()='Пароль']"
    "/ancestor::div[contains(@class, 'input')]"
    "//div[contains(@class, 'input__icon-action')]"
)
    PASSWORD_FIELD_ACTIVE = (
        By.XPATH,
        "//div[contains(@class, 'input_status_active')"
        " and .//label[normalize-space()='Пароль']]"
    )
    