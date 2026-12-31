import json
import os

def loadJson(path):
    return json.loads(open(path, "rt", encoding="utf-8").read())

def createPressureCuttingRecipe(values):
    # Get input
    inputItem = values["input"]
    # Get inputItemCount, if it exists
    if "inputCount" in values.keys():
        inputItemCount = values["inputCount"]
    else:
        inputItemCount = 1
    # Get output
    outputItem = values["output"]
    # Get outputItemCount, if it exists
    if "outputCount" in values.keys():
        outputItemCount = values["outputCount"]
    else:
        outputItemCount = 1
    # Get fluid
    inputFluid = values["fluid"]
    # Get fluidCount
    inputFluidCount = values["fluidCount"]
    # Get recipe name if it exists, otherwise use outputItem name
    if "name" in values.keys():
        name = values["name"] + ".json"
    else:
        name = outputItem.split(":")[-1] + ".json"
    
    print(inputItem, outputItem, inputFluid, inputFluidCount, name)

    # Create recipe
    recipe = {"type": "createindustrial:pressure_cutting", "ingredients": [], "results": []}
    # Add input to output
    ingredient = {"item": inputItem}
    if (inputItemCount > 1):
        ingredient["count"] = inputItemCount
    recipe["ingredients"].append(ingredient)

    print(json.dumps(recipe, indent=4))
    return

def createRecipes(values):
    outputList = []
    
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
                outputList.append(createPressureCuttingRecipe(value))
            case "super_pressure_cutting":
                continue

    return outputList


inputJson = loadJson("input/input.json")

createRecipes(inputJson)
