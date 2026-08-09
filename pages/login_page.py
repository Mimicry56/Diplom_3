import allure
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Перейти на страницу восстановления пароля")
    def go_to_recovery_page(self):
        self.click_element(LoginPageLocators.RECOVERY_LINK)

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.send_keys_to_element(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.send_keys_to_element(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку входа")
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Войти в аккаунт")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Проверить, что открыта страница восстановления пароля")
    def is_recovery_page_open(self):
        return self.is_current_url_contains("/forgot-password")
    