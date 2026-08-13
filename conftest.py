import os

import pytest
from selenium import webdriver

from data import generate_user
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from urls import LOGIN_URL, MAIN_URL


@pytest.fixture
def driver():
    selenoid_url = os.getenv("SELENOID_URL")

    options = webdriver.ChromeOptions()

    if selenoid_url:
        driver = webdriver.Remote(
            command_executor=selenoid_url,
            options=options
        )
    else:
        driver = webdriver.Chrome(options=options)

    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def user():
    return generate_user()


@pytest.fixture
def registered_user(driver, user):
    login_page = LoginPage(driver)
    registration_page = RegistrationPage(driver)

    login_page.open(LOGIN_URL)
    login_page.click_create_account_button()

    registration_page.register_user(
        user.first_name,
        user.last_name,
        user.username,
        user.email,
        user.password
    )

    login_page.wait_for_url(LOGIN_URL)

    return user


@pytest.fixture
def authorized_user(driver, registered_user):
    login_page = LoginPage(driver)
    main_page = MainPage(driver)

    login_page.open(LOGIN_URL)

    login_page.login(
        registered_user.username,
        registered_user.password
    )

    main_page.wait_for_url(MAIN_URL)

    return registered_user