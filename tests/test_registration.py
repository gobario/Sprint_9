import allure

from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from urls import LOGIN_URL


@allure.feature("Создание аккаунта")
class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя")
    def test_user_registration(self, driver, user):
        login_page = LoginPage(driver)
        registration_page = RegistrationPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login_page.open(LOGIN_URL)

        with allure.step("Перейти на страницу регистрации"):
            login_page.click_create_account_button()

        with allure.step("Заполнить форму и зарегистрировать пользователя"):
            registration_page.register_user(
                user.first_name,
                user.last_name,
                user.username,
                user.email,
                user.password
            )

        with allure.step("Проверить переход на страницу авторизации"):
            login_page.wait_for_url(LOGIN_URL)
            assert login_page.get_current_url() == LOGIN_URL

        with allure.step("Проверить отображение формы авторизации"):
            assert login_page.is_login_form_displayed()