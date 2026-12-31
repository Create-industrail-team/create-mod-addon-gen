import json
import os

def load_json(path):
    return json.loads(open(path, "rt", encoding="utf-8").read())

def create_pressure_cutting_recipe(values):
    # Get input
    input_item = values["input"]
    # Get input_item_count, if it exists
    if "inputCount" in values.keys():
        input_item_count = values["inputCount"]
    else:
        input_item_count = 1
    # Get output
    output_item = values["output"]
    # Get output_item_count, if it exists
    if "outputCount" in values.keys():
        output_item_count = values["outputCount"]
    else:
        output_item_count = 1
    # Get fluid
    input_fluid = values["fluid"]
    # Get fluidCount
    input_fluid_count = values["fluidCount"]
    # Get recipe name if it exists, otherwise use output_item name
    if "name" in values.keys():
        name = values["name"] + ".json"
    else:
        name = output_item.split(":")[-1] + ".json"


    print(input_item, output_item, input_fluid, input_fluid_count, name)

    # Create recipe
    recipe = {"type": "createindustrial:pressure_cutting", "ingredients": [], "results": []}
    # Add input to output
    ingredient = {"item": input_item}
    if input_item_count > 1:
        ingredient["count"] = input_item_count
    recipe["ingredients"].append(ingredient)

    print(json.dumps(recipe, indent=4))
    return

def create_recipes(values):
    output_list = []

    for i in range(len(values)):
        value = values[i]
        type = value["type"]
        del value["type"]
        match type:
            case "engraver":
                continue
            case "filling":
                continue
            case "pressure_cutting":
                output_list.append(create_pressure_cutting_recipe(value))
            case "super_pressure_cutting":
                continue

    return output_list


inputJson = load_json("input/recipe_gen/recipe_list.json")

create_recipes(inputJson)
