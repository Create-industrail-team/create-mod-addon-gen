from abc import abstractmethod, ABC


class Ingredient(ABC):
    def __init__(self, name: str, count: int):
        self.name = name
        self.count = count

    @abstractmethod
    def get_type(self):
        pass

class ItemIngredient(Ingredient):
    def get_type(self):
        return "item"


class FluidIngredient(Ingredient):
    def get_type(self):
        return "fluid"

class GenericRecipe:
    def __init__(self):
        self.recipe_type = None
        self.name = None
        self.input_ingredients: list = []
        self.output_ingredients: list = []

    def add_input_ingredient(self, ingredient: Ingredient):
        if not isinstance(ingredient, Ingredient):
            raise ValueError('add_input_ingredient parameter must be a type or subclass of Ingredient')
        else:
            self.input_ingredients.append(ingredient)

    def add_output_ingredient(self, ingredient: Ingredient):
        if not isinstance(ingredient, Ingredient):
            raise ValueError('add_output_ingredient parameter must be a type or subclass of Ingredient')
        else:
            self.output_ingredients.append(ingredient)

    def set_type(self, recipe_type: str):
        self.recipe_type = recipe_type

    def set_name(self, name: str):
        self.name = name

    # Generates a recipe and saves it with its name
    def generate_recipe(self) -> dict:
        recipe = {"type": self.recipe_type,
                  "ingredients": [],
                  "results": []}

        for i in self.input_ingredients:
            ingredient_type = i.get_type()

            ingredient = {}
            match ingredient_type:
                case "item":
                    # Create an ingredient with item type
                    ingredient["item"] = i.name
                    # Add ingredient for each count
                    for i in range(i.count):
                        recipe["ingredients"].append(ingredient)
                case "fluid":
                    # Required for fluids
                    ingredient["type"] = "neoforge:single"
                    # Add fluid type
                    ingredient["fluid"] = i.name
                    # Add fluid amount
                    ingredient["amount"] = i.count

        for i in self.output_ingredients:
            ingredient_type = i.get_type()

            ingredient = {}
            match ingredient_type:
                case "item":
                    # Create an ingredient with item type
                    ingredient["id"] = i.name
                    # Add ingredient for each count
                    if i.count > 1:
                        ingredient["count"] = i.count

                    recipe["results"].append(ingredient)
                case "fluid":
                    # Add fluid type
                    ingredient["id"] = i.name
                    # Add fluid amount
                    ingredient["amount"] = i.count

        if self.name is None:
            raise Exception('Recipe name not specified for recipe: \n' + str(recipe))

        if self.recipe_type is None:
            raise Exception('Recipe type not specified for recipe: \n' + str(recipe))

        return recipe

recipe = GenericRecipe()
recipe.add_input_ingredient(ItemIngredient("minecraft:stone", 1))
recipe.add_output_ingredient(ItemIngredient("minecraft:cobblestone", 5))
recipe.set_name("cobblestone")
recipe.set_type("createindustrial:engraving")
recipe.generate_recipe()