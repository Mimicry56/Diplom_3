import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from src.constants import BASE_URL


class MainPage(BasePage):
    @allure.step("Перейти в ленту заказов")
    def go_to_feed(self):
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step("Перейти в личный кабинет")
    def go_to_profile(self):
        self.click_element(MainPageLocators.PROFILE_BUTTON)

    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Открыть карточку ингредиента")
    def open_ingredient_modal(self, ingredient_name):
        locator = self.get_ingredient_locator(ingredient_name)
        self.scroll_to_element(locator)
        self.click_element(locator)

    @allure.step("Перетащить ингредиент в заказ")
    def drag_ingredient_to_order(self, ingredient_name):
        source_locator = self.get_ingredient_locator(ingredient_name)
        self.drag_and_drop(source_locator, MainPageLocators.BUN_DROP_ZONE)
        
    @allure.step("Получить счётчик ингредиента")
    def get_ingredient_counter(self, ingredient_name):
        locator = self.get_locator(MainPageLocators.INGREDIENT_COUNTER_BY_NAME, name=ingredient_name)
        elements = self.find_elements(locator)
        
        if not elements:
            return 0

        text = elements[0].text
        return int(text) if text.isdigit() else 0

    @allure.step("Оформить заказ")
    def place_order(self):
        self.click_element(MainPageLocators.ORDER_BUTTON)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        self.wait_until(
            lambda driver: (
                self.wait_for_element(
                    MainPageLocators.ORDER_MODAL_NUMBER
                ).text.strip().lstrip("#")
                not in ("", "9999")
            )
        )
        return self.wait_for_element(MainPageLocators.ORDER_MODAL_NUMBER).text.strip().lstrip("#")  

    @allure.step("Проверить, что модальное окно открыто")
    def is_modal_open(self):
        return self.wait_for_element(MainPageLocators.MODAL).is_displayed()

    @allure.step("Проверить, что модальное окно закрыто")
    def is_modal_closed(self):
        return self.is_element_not_visible(MainPageLocators.MODAL)

    @allure.step("Сформировать локатор ингредиента")
    def get_ingredient_locator(self, ingredient_name):
        return self.get_locator(MainPageLocators.INGREDIENT_CARD_BY_NAME, name=ingredient_name)

    @allure.step("Создать заказ из выбранных ингредиентов")
    def create_order(self, *ingredient_names):
        for ingredient_name in ingredient_names:
            self.drag_ingredient_to_order(ingredient_name)

        self.place_order()

    @allure.step("Проверить, что открыта лента заказов")
    def is_feed_open(self):
        return self.is_current_url_contains("/feed")

    @allure.step("Проверить, что открыт конструктор")
    def is_constructor_open(self):
        return self.wait_until(lambda driver: driver.current_url.rstrip("/") == BASE_URL.rstrip("/"))

    @allure.step("Перейти на страницу входа")
    def go_to_login(self):
        self.click_element(MainPageLocators.LOGIN_TO_ACCOUNT_BUTTON)
        