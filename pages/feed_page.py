import allure
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Получить количество выполненных заказов за все время")
    def get_total_done(self):
        return int(self.get_text_from_element(FeedPageLocators.TOTAL_DONE).strip())

    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_done(self):
        return int(self.get_text_from_element(FeedPageLocators.TODAY_DONE).strip())

    @allure.step("Открыть первый заказ в ленте")
    def open_first_order(self):
        self.click_element(FeedPageLocators.FIRST_ORDER_CARD)

    @allure.step("Проверить, что открыто модальное окно заказа")
    def is_order_modal_open(self):
        return self.is_displayed(FeedPageLocators.ORDER_MODAL)

    @allure.step("Проверить, что заказ есть в ленте")
    def is_order_in_feed(self, order_number):
        order_number = str(order_number).strip().lstrip("#").zfill(6)
        locator = self.get_locator(FeedPageLocators.ORDER_CARD_BY_NUMBER, number=order_number)
        return self.wait_for_element(locator).is_displayed()

    @allure.step("Проверить, что заказ есть в разделе «В работе»")
    def is_order_in_work(self, order_number):
        locator = self.get_locator(FeedPageLocators.ORDER_IN_WORK_BY_NUMBER, number=order_number)
        return self.wait_for_element(locator).is_displayed()

    @allure.step("Проверить увеличение количества заказов за всё время")
    def is_total_done_greater_than(self, old_value):
        return self.wait_for_int_greater_than(FeedPageLocators.TOTAL_DONE, old_value)

    @allure.step("Проверить увеличение количества заказов за сегодня")
    def is_today_done_greater_than(self, old_value):
        return self.wait_for_int_greater_than(FeedPageLocators.TODAY_DONE, old_value)