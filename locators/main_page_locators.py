from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGOUT_BUTTON = (
        By.XPATH,
        "//a[text()='Выход']"
    )

    @staticmethod
    def recipe_card_by_name(recipe_name):
        return (
            By.XPATH,
            f"//a[text()='{recipe_name}']"
        )