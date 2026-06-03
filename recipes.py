import copy
class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self.quantity = quantity  
        self.unit = unit
    @property
    def quantity(self) -> float:
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        try:
            float_value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Количество должно быть числом")
            
        if float_value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = float_value

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Ingredient):
            return False
        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title: str, ingredients: list = None):
        self.title = title
        self.ingredients = [] if ingredients is None else list(ingredients)

    def add_ingredient(self, ingredient: Ingredient):
        for existing in self.ingredients:
            if existing == ingredient:
                existing.quantity += ingredient.quantity
                return
        self.ingredients.append(copy.deepcopy(ingredient))

    @staticmethod
    def is_valid_ratio(ratio) -> bool:
        if isinstance(ratio, (int, float)) and not isinstance(ratio, bool):
            return ratio > 0
        return False

    def scale(self, ratio: float):
        if not self.is_valid_ratio(ratio):
            raise ValueError("Коэффициент масштабирования должен быть положительным числом")
        
        scaled_ingredients = []
        for ing in self.ingredients:
            scaled_ingredients.append(Ingredient(ing.name, ing.quantity * ratio, ing.unit))
            
        return self.__class__(self.title, scaled_ingredients)

    def __len__(self) -> int:
        return len(self.ingredients)

    def __str__(self) -> str:
        ingredients_str = "\n".join(f"  - {ing}" for ing in self.ingredients)
        return f"Рецепт: {self.title}\nИнгредиенты:\n{ingredients_str}"


class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients: list = None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio: float):
        scaled_recipe = super().scale(ratio)
        return DietaryRecipe(scaled_recipe.title, self.diet_type, scaled_recipe.ingredients)

    def __str__(self) -> str:
        base_str = super().__str__()
        lines = base_str.split("\n")
        lines[0] = f"[{self.diet_type}] {lines[0]}"
        return "\n".join(lines)


class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float):
        if not isinstance(portions, (int, float)) or portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        
        scaled_recipe = recipe.scale(portions)
        for ing in scaled_recipe.ingredients:
            self._items.append((ing, recipe.title))

    def remove_recipe(self, title: str):
        self._items = [item for item in self._items if item[1] != title]

    def get_list(self) -> list:
        totals = {}
        for ing, _ in self._items:
            key = (ing.name, ing.unit)
            if key in totals:
                totals[key] += ing.quantity
            else:
                totals[key] = ing.quantity
        
        result = [Ingredient(name, qty, unit) for (name, unit), qty in totals.items()]
        result.sort(key=lambda x: x.name)
        return result

    def __add__(self, other: 'ShoppingList') -> 'ShoppingList':
        if not isinstance(other, ShoppingList):
            return NotImplemented
        combined_list = ShoppingList()
        combined_list._items = copy.deepcopy(self._items) + copy.deepcopy(other._items)
        return combined_list
