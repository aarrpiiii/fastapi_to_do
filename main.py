from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict

app = FastAPI(
    title="Simple Item Management API",
    description="A basic example of Pydantic models, path parameters, and request body handling. Now includes DELETE.",
    version="1.0.1" 
)


class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

fake_database: Dict[int, Item] = {
    1: Item(name="Laptop", description="High-performance machine", price=1200.0, tax=120.0),
    2: Item(name="Mouse", description="Ergonomic design", price=25.0),
}




@app.get("/", tags=["Root"])
async def read_root():
    """
    A simple root endpoint to welcome the user.
    """
    return {"message": "Welcome to the FastAPI Simple Item API"}

@app.get("/items/{item_id}", response_model=Item, tags=["Items"])
async def read_item(item_id: int):
    """
    Retrieve details for a specific item using its ID (path parameter).
    """
    if item_id not in fake_database:
        
        raise HTTPException(status_code=404, detail=f"Item with ID {item_id} not found")
    
   
    return fake_database[item_id]

@app.post("/items/", response_model=Item, status_code=201, tags=["Items"])
async def create_item(item: Item):
    """
    Create a new item. The request body must match the Item Pydantic model.
    """
    
    new_id = max(fake_database.keys()) + 1
    
    
    fake_database[new_id] = item
    
    
    print(f"Item created with ID: {new_id}")
    return item

@app.get("/items/", response_model=Dict[int, Item], tags=["Items"])
async def list_items():
    """
    Returns a list of all items currently in the database.
    """
    return fake_database

@app.delete("/items/{item_id}", tags=["Items"])
async def delete_item(item_id: int):
    """
    Delete a specific item using its ID (path parameter).
    Returns a success message upon deletion.
    """
    if item_id not in fake_database:
       
        raise HTTPException(status_code=404, detail=f"Item with ID {item_id} not found")

   
    del fake_database[item_id]

   
    return {"message": f"Item with ID {item_id} successfully deleted."}
