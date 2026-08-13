from selenium.webdriver.common.by import By


class LoginPageLocators:
    CREATE_ACCOUNT_BUTTON = (
        By.CSS_SELECTOR,
        'a[href="/signup"]'
    )
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[text()='Войти']"
    )