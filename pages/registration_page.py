from pages.base_page import BasePage
from locators.registration_page_locators import RegistrationPageLocators


class RegistrationPage(BasePage):
    def fill_first_name(self, first_name):
        self.set_text(
            RegistrationPageLocators.FIRST_NAME_INPUT,
            first_name
        )

    def fill_last_name(self, last_name):
        self.set_text(
            RegistrationPageLocators.LAST_NAME_INPUT,
            last_name
        )

    def fill_username(self, username):
        self.set_text(
            RegistrationPageLocators.USERNAME_INPUT,
            username
        )

    def fill_email(self, email):
        self.set_text(
            RegistrationPageLocators.EMAIL_INPUT,
            email
        )

    def fill_password(self, password):
        self.set_text(
            RegistrationPageLocators.PASSWORD_INPUT,
            password
        )

    def click_create_account_button(self):
        self.click_element(
            RegistrationPageLocators.CREATE_ACCOUNT_BUTTON
        )

    def register_user(
        self,
        first_name,
        last_name,
        username,
        email,
        password
    ):
        self.fill_first_name(first_name)
        self.fill_last_name(last_name)
        self.fill_username(username)
        self.fill_email(email)
        self.fill_password(password)
        self.click_create_account_button()