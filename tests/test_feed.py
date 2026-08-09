import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from src.constants import BUN_NAME, FILLING_NAME


class TestFeed:
    @allure.title("Клик по заказу открывает окно деталей")
    def test_order_card_opens_modal(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.go_to_feed()
        feed_page.open_first_order()

        assert feed_page.is_order_modal_open()

    @allure.title("Заказ пользователя отображается в ленте заказов")
    def test_user_order_is_visible_in_feed(self, driver, auth_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.create_order(BUN_NAME, FILLING_NAME)
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()
        main_page.go_to_feed()

        assert feed_page.is_order_in_feed(order_number)
        
    @allure.title("Счётчик выполненных заказов за всё время увеличивается")
    def test_total_done_increases(self, driver, auth_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.go_to_feed()
        before = feed_page.get_total_done()
        main_page.go_to_constructor()
        main_page.create_order(BUN_NAME, FILLING_NAME)
        main_page.close_modal()
        main_page.go_to_feed()

        assert feed_page.is_total_done_greater_than(before)

    @allure.title("Счётчик выполненных заказов за сегодня увеличивается")
    def test_today_done_increases(self, driver, auth_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.go_to_feed()
        before = feed_page.get_today_done()
        main_page.go_to_constructor()
        main_page.create_order(BUN_NAME, FILLING_NAME)
        main_page.close_modal()
        main_page.go_to_feed()

        assert feed_page.is_today_done_greater_than(before)

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_appears_in_work(self, driver, auth_user):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.create_order(BUN_NAME, FILLING_NAME)
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()
        main_page.go_to_feed()

        assert feed_page.is_order_in_work(order_number)
