import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.password_recovery_page import PasswordRecoveryPage
from src.constants import RECOVERY_EMAIL, RECOVERY_PASSWORD

class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_recovery_link_opens_page(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.go_to_login()
        login_page.go_to_recovery_page()

        assert login_page.is_recovery_page_open()

    @allure.title("Ввод почты и нажатие кнопки восстановления")
    def test_restore_password(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        recovery_page = PasswordRecoveryPage(driver)
        main_page.go_to_login()
        login_page.go_to_recovery_page()
        recovery_page.enter_email(RECOVERY_EMAIL)
        recovery_page.click_recovery_button()

        assert recovery_page.is_password_field_displayed()

    @allure.title("Кнопка показывает пароль и активирует поле")
    def test_toggle_password_shows_password(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        recovery_page = PasswordRecoveryPage(driver)
        main_page.go_to_login()
        login_page.go_to_recovery_page()
        recovery_page.enter_email(RECOVERY_EMAIL)
        recovery_page.click_recovery_button()
        recovery_page.enter_password(RECOVERY_PASSWORD)
        recovery_page.toggle_password_visibility()

        assert recovery_page.is_password_field_active()
