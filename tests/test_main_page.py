import allure
from pages.main_page import MainPage
from src.constants import BUN_NAME, FILLING_NAME


class TestMainPage:
    @allure.title("Переход в конструктор")
    def test_constructor_link_opens_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_feed()
        main_page.go_to_constructor()

        assert main_page.is_constructor_open()

    @allure.title("Переход в ленту заказов")
    def test_feed_link_opens_feed(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_feed()

        assert main_page.is_feed_open()

    @allure.title("Клик по ингредиенту открывает окно деталей")
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_modal(BUN_NAME)

        assert main_page.is_modal_open()

    @allure.title("Клик по крестику закрывает окно деталей")
    def test_modal_closes_by_cross_click(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_modal(BUN_NAME)
        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title("Счётчик ингредиента увеличивается после добавления")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        before = main_page.get_ingredient_counter(FILLING_NAME)
        main_page.drag_ingredient_to_order(FILLING_NAME)
        after = main_page.get_ingredient_counter(FILLING_NAME)

        assert after == before + 1

    @allure.title("Авторизованный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, auth_user):
        main_page = MainPage(driver)
        main_page.create_order(BUN_NAME, FILLING_NAME)

        assert main_page.is_modal_open()
