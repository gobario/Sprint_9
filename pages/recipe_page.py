from pages.base_page import BasePage
from locators.recipe_page_locators import RecipePageLocators


class RecipePage(BasePage):
    def fill_recipe_name(self, name):
        self.set_text(
            RecipePageLocators.RECIPE_NAME_INPUT,
            name
        )

    def fill_ingredient_name(self, ingredient):
        self.set_text(
            RecipePageLocators.INGREDIENT_NAME_INPUT,
            ingredient
        )

    def select_ingredient(self, ingredient):
        self.click_element(
            RecipePageLocators.ingredient_option(ingredient)
        )

    def fill_ingredient_amount(self, amount):
        self.set_text(
            RecipePageLocators.INGREDIENT_AMOUNT_INPUT,
            amount
        )

    def click_add_ingredient(self):
        self.click_element(
            RecipePageLocators.ADD_INGREDIENT_BUTTON
        )

    def fill_cooking_time(self, cooking_time):
        self.set_text(
            RecipePageLocators.COOKING_TIME_INPUT,
            cooking_time
        )

    def fill_description(self, description):
        self.set_text(
            RecipePageLocators.DESCRIPTION_INPUT,
            description
        )

    def upload_image(self, image_path):
        self.find_present_element(
            RecipePageLocators.IMAGE_INPUT
        ).send_keys(str(image_path))

    def click_create_recipe(self):
        self.click_element(
            RecipePageLocators.CREATE_RECIPE_BUTTON
        )

    def create_recipe(
        self,
        name,
        ingredient,
        amount,
        cooking_time,
        description,
        image_path
    ):
        self.fill_recipe_name(name)

        self.fill_ingredient_name(ingredient)
        self.select_ingredient(ingredient)
        self.fill_ingredient_amount(amount)

        self.click_add_ingredient()

        self.fill_cooking_time(cooking_time)
        self.fill_description(description)
        self.upload_image(image_path)

        self.click_create_recipe()