from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

# this is our fake database
inventory = {} 

# "inventory": {
#     "name": "johnny's",
#     "price": 10
#   }

class Item(BaseModel):
    name: str
    price: float


@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id not in inventory:
        return {"Error": "Item not found"}
    
    # Return the actual item from the database, plus the query if provided
    return {"item_data": inventory[item_id],}

# It creates an item and adds it to the inventory
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    if item_id in inventory:
        return {"Error": "Item ID already exists"}
    
    inventory[item_id] = item # Save the payload to the dictionary
    return {"Success": "Item created", "item_id": item_id, "data": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in inventory:
        return {"Error": "Item not found. Cannot update."}
    inventory[item_id] = item 
    return {"Success": "Item updated", "item_id": item_id, "data": item}

@app.get("/items/")
def read_items():
    return {"item_data": inventory}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in inventory:
        return {"Error": "Item not found"}
    
    del inventory[item_id]
    return {"Success": "Item deleted", "item_id": item_id}

@app.get("/external-api")
def read_external_api():
    response = requests.get("https://pokeapi.co/api/v2/pokemon/3")
    return {"data": response.json()}