import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from pages.login_page import LoginPage
from src.api_methods import StellarBurgerApiClient
from src.constants import BASE_URL, LOGIN_URL
from src.helpers import generate_user_data


@pytest.fixture(
        params=[
            "chrome", "firefox"
        ]
    )
def driver(request):
    browser_name = request.param
    browser = None
    if browser_name == "chrome":
        browser = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
    elif browser_name == "firefox":
        browser = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )
    else:
        raise ValueError("Can't create instance for this browser param")

    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    browser.quit()



@pytest.fixture
def auth_user(driver):
    api_client = StellarBurgerApiClient()
    user_data = generate_user_data()
    registration_response = api_client.register_user(user_data)

    driver.get(LOGIN_URL)

    login_page = LoginPage(driver)
    login_page.login(user_data["email"], user_data["password"])

    yield user_data

    api_client.delete_user(registration_response["accessToken"])
    