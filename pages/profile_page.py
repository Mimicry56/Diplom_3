import allure
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage(BasePage):
    @allure.step("Перейти в историю заказов")
    def go_to_history(self):
        self.click_element(ProfilePageLocators.HISTORY_LINK)
        self.wait_until(EC.url_contains("/account/order-history"))

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)
        self.wait_until(EC.url_contains("/login"))

    @allure.step("Проверить, что открыт профиль")
    def is_profile_open(self):
        return self.wait_until(EC.url_contains("/account/profile"))

    @allure.step("Проверить, что открыта история заказов")
    def is_history_open(self):
        return self.wait_until(EC.url_contains("/account/order-history"))
    
    @allure.step("Проверить, что открыта страница входа")
    def is_login_page_open(self):
        return self.wait_until(EC.url_contains("/login"))

    @allure.step("Проверить, что заказ есть в истории")
    def is_order_in_history(self, order_number):
        locator = self.get_locator(ProfilePageLocators.ORDER_BY_NUMBER, number=order_number)
        return self.wait_for_element(locator).is_displayed()
    