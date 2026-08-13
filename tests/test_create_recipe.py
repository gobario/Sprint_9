import allure

from pages.recipe_page import RecipePage
from pages.main_page import MainPage
from urls import CREATE_RECIPE_URL, MAIN_URL
from data import RecipeData, RECIPE_IMAGE_PATH


@allure.feature("Создание рецепта")
class TestCreateRecipe:

    @allure.title("Успешное создание нового рецепта")
    def test_create_recipe(self, driver, authorized_user):
        recipe_page = RecipePage(driver)
        main_page = MainPage(driver)

        with allure.step("Открыть страницу создания рецепта"):
            recipe_page.open(CREATE_RECIPE_URL)

        with allure.step("Заполнить форму создания рецепта"):
            recipe_page.create_recipe(
                RecipeData.NAME,
                RecipeData.INGREDIENT,
                RecipeData.AMOUNT,
                RecipeData.COOKING_TIME,
                RecipeData.DESCRIPTION,
                RECIPE_IMAGE_PATH
            )

        with allure.step("Дождаться создания рецепта"):
            recipe_page.wait_for_url_contains("/recipes/")

        with allure.step("Перейти на главную страницу"):
            main_page.open(MAIN_URL)

        with allure.step("Проверить отображение созданного рецепта"):
            assert main_page.is_recipe_displayed(
                RecipeData.NAME
            )