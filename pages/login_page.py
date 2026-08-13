from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    def click_create_account_button(self):
        self.click_element(
            LoginPageLocators.CREATE_ACCOUNT_BUTTON
        )

    def is_login_form_displayed(self):
        return self.is_element_visible(
            LoginPageLocators.EMAIL_INPUT
        )

    def fill_username(self, username):
        self.set_text(
            LoginPageLocators.EMAIL_INPUT,
            username
        )

    def fill_password(self, password):
        self.set_text(
            LoginPageLocators.PASSWORD_INPUT,
            password
        )

    def click_login_button(self):
        self.click_element(
            LoginPageLocators.LOGIN_BUTTON
        )

    def login(self, username, password):
        self.fill_username(username)
        self.fill_password(password)
        self.click_login_button()