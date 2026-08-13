import allure

from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import LOGIN_URL, MAIN_URL


@allure.feature("Авторизация")
class TestLogin:

    @allure.title("Успешная авторизация пользователя")
    def test_user_login(self, driver, registered_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login_page.open(LOGIN_URL)

        with allure.step("Ввести логин и пароль"):
            login_page.login(
                registered_user.username,
                registered_user.password
            )

        with allure.step("Проверить переход на главную страницу"):
            main_page.wait_for_url(MAIN_URL)
            assert main_page.get_current_url() == MAIN_URL

        with allure.step("Проверить отображение кнопки выхода"):
            assert main_page.is_logout_button_displayed()