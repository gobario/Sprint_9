from selenium.webdriver.common.by import By


class RecipePageLocators:
    RECIPE_NAME_INPUT = (
        By.XPATH,
        "//div[text()='Название рецепта']/following-sibling::input"
    )

    BREAKFAST_TAG = (
        By.XPATH,
        "//span[text()='Завтрак']/preceding-sibling::button"
    )

    LUNCH_TAG = (
        By.XPATH,
        "//span[text()='Обед']/preceding-sibling::button"
    )

    DINNER_TAG = (
        By.XPATH,
        "//span[text()='Ужин']/preceding-sibling::button"
    )

    INGREDIENT_NAME_INPUT = (
        By.XPATH,
        "//div[text()='Ингредиенты']/following-sibling::input"
    )

    INGREDIENT_AMOUNT_INPUT = (
        By.XPATH,
        "//div[contains(@class, 'ingredientsAmountInputContainer')]//input"
    )

    ADD_INGREDIENT_BUTTON = (
        By.XPATH,
        "//div[text()='Добавить ингредиент']"
    )

    COOKING_TIME_INPUT = (
        By.XPATH,
        "//div[text()='Время приготовления']/following-sibling::input"
    )

    DESCRIPTION_INPUT = (
        By.XPATH,
        "//div[text()='Описание рецепта']/following-sibling::textarea"
    )

    IMAGE_INPUT = (
        By.CSS_SELECTOR,
        "input[type='file']"
    )

    CREATE_RECIPE_BUTTON = (
        By.XPATH,
        "//button[text()='Создать рецепт']"
    )

    @staticmethod
    def ingredient_option(ingredient_name):
        return (
            By.XPATH,
            f"//div[text()='{ingredient_name}']"
        )