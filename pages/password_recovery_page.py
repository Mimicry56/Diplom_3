import allure
from locators.password_recovery_locators import PasswordRecoveryLocators
from pages.base_page import BasePage


class PasswordRecoveryPage(BasePage):
    @allure.step("Ввести email")
    def enter_email(self, email):
        self.send_keys_to_element(PasswordRecoveryLocators.EMAIL_INPUT, email)

    @allure.step("Нажать кнопку «Восстановить»")
    def click_recovery_button(self):
        self.click_element(PasswordRecoveryLocators.RECOVERY_BUTTON)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.send_keys_to_element(PasswordRecoveryLocators.PASSWORD_INPUT, password)    

    @allure.step("Нажать кнопку показать или скрыть пароль")
    def toggle_password_visibility(self):
        self.click_element(PasswordRecoveryLocators.SHOW_HIDE_PASSWORD_BUTTON)

    @allure.step("Проверить, что поле нового пароля отображается")
    def is_password_field_displayed(self):
        element = self.wait_for_element(PasswordRecoveryLocators.PASSWORD_INPUT)
        return element.is_displayed()
    
    @allure.step("Проверить, что поле пароля активно")
    def is_password_field_active(self):
        return self.is_displayed(PasswordRecoveryLocators.PASSWORD_FIELD_ACTIVE)
