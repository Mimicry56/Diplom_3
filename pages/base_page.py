from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
from src.constants import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        self.wait_until(EC.element_to_be_clickable(locator)).click()

    def scroll_to_element(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def get_text_from_element(self, locator):
        return self.wait_for_element(locator).text
    
    def send_keys_to_element(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def is_displayed(self, locator):
        return self.wait_for_element(locator).is_displayed()
    
    def is_element_not_visible(self, locator):
        return self.wait_until(EC.invisibility_of_element_located(locator))

    def is_current_url_contains(self, part):
        return self.wait_until(EC.url_contains(part))

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)

        ActionChains(self.driver).drag_and_drop(source,target).perform()

    def wait_until(self, condition):
        return WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(condition)

    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(EC.visibility_of_element_located(locator))
    
    def get_locator(self, locator, **kwargs):
        return (
            locator[0],
            locator[1].format(**kwargs)
        )

    def get_int_text(self, locator):
        return int(self.get_text_from_element(locator).strip())

    def wait_for_int_greater_than(self, locator, old_value):
        return self.wait_until(lambda _: self.get_int_text(locator) > old_value)