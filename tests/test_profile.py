import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from src.constants import BUN_NAME, FILLING_NAME

class TestProfile:
    @allure.title("Переход в личный кабинет")
    def test_profile_link_opens_profile(self, driver, auth_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        main_page.go_to_profile()

        assert profile_page.is_profile_open()

    @allure.title("Переход в историю заказов")
    def test_history_link_opens_history(self, driver, auth_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        main_page.go_to_profile()
        profile_page.go_to_history()

        assert profile_page.is_history_open()

    @allure.title("Созданный заказ отображается в истории заказов")
    def test_created_order_is_visible_in_history(self, driver, auth_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        main_page.create_order(BUN_NAME, FILLING_NAME)
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()
        main_page.go_to_profile()
        profile_page.go_to_history()

        assert profile_page.is_order_in_history(order_number)

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, auth_user):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        main_page.go_to_profile()
        profile_page.logout()

        assert profile_page.is_login_page_open()
        