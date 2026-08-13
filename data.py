from dataclasses import dataclass
from uuid import uuid4
from pathlib import Path


@dataclass
class User:
    first_name: str
    last_name: str
    username: str
    email: str
    password: str


def generate_user():
    unique_id = uuid4().hex[:8]

    return User(
        first_name="Dmitrii",
        last_name="Tester",
        username=f"dmitrii_{unique_id}",
        email=f"dmitrii_{unique_id}@test.ru",
        password="Test12345!"
    )

APP_DIR = Path(__file__).parent
RECIPE_IMAGE_PATH = APP_DIR / "assets" / "recipe.jpg"


class RecipeData:
    NAME = "Test recipe"
    INGREDIENT = "картофель"
    AMOUNT = "100"
    COOKING_TIME = "30"
    DESCRIPTION = "Test recipe description"