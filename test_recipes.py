import pytest
from recipes import Ingredient, Recipe, ShoppingList

def test_ingredient_creation():
    ing = Ingredient("Мука", 500, "г")
    assert ing.name == "Мука"
    assert ing.quantity == 500.0

def test_ingredient_invalid_quantity():
    with pytest.raises(ValueError):
        Ingredient("Сахар", -10, "г")

def test_recipe_add_ingredient():
    recipe = Recipe("Тесто")
    recipe.add_ingredient(Ingredient("Мука", 200, "г"))
    recipe.add_ingredient(Ingredient("Мука", 300, "г"))
    assert len(recipe) == 1 
    assert recipe.ingredients[0].quantity == 500.0

def test_shopping_list_aggregation():
    r1 = Recipe("Салат")
    r1.add_ingredient(Ingredient("Томат", 2, "шт"))
    r2 = Recipe("Суп")
    r2.add_ingredient(Ingredient("Томат", 3, "шт"))
    
    sl = ShoppingList()
    sl.add_recipe(r1, 1)
    sl.add_recipe(r2, 1)
    
    lst = sl.get_list()
    assert lst[0].name == "Томат"
    assert lst[0].quantity == 5.0
