from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def is_logout_button_displayed(self):
        return self.is_element_visible(
            MainPageLocators.LOGOUT_BUTTON
        )

    def is_recipe_displayed(self, recipe_name):
        return self.is_element_visible(
            MainPageLocators.recipe_card_by_name(recipe_name)
        )