from fastapi import FastAPI,Path
from typing import Annotated
import uvicorn

app = FastAPI(title="iPhone Store",)

@app.get("/")
def hello() -> dict:
    return {"message" : "Hello world"}

phones = [
    {"id" : 1, "name" : "iPhone 11", "price" : 200},
    {"id" : 2, "name" : "iPhone 12", "price" : 300},
    {"id" : 3, "name" : "iPhone 13", "price" : 400},
    {"id" : 4, "name" : "iPhone 14", "price" : 500},
    {"id" : 5, "name" : "iPhone 15", "price" : 600}
]


@app.get("/phones/")
def take_phones() -> list:
    return phones


@app.get("/phones/{phone_id}")
def take_phone(phone_id: Annotated[int, Path(ge=1, le=5)]) -> dict:
    for phone in phones:
        if phone.get("id") == phone_id:
            return phone
        
@app.post("/iphone/")
def add_phone(name:str,price:int) -> dict:
    phones.append(
        {
            "id" : len(phones) + 1,
            "name" : name,
            "price" : price
        }
    )

    return {"message" : "Phone add successfull!!!"}

@app.delete("/phones/{phone_id}")
def delete_phone(phone_id : int) -> dict:
    for phone in phones:
        if phone.get("id") == phone_id:
            phones.remove(phone)    

            return  {"message":"Delete phone successfull"}




if __name__ == "__main__":
    uvicorn.run(app,port=8001)