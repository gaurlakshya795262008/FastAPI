# Creating the actual Routes with FastAPI using APIRouter

from fastapi import APIRouter
from src.utils.utils import get_all_products

productRoute =  APIRouter()

@productRoute.get("/get_products")
def getAllProducts():
    return get_all_products()

#Path param creation
@productRoute.get("/{id}")
def getOneProducts(id:int):
    print(id)
    all_products = get_all_products()
    for prod in all_products:
        if prod["id"] == id:
            return prod
    return {
            "message":"product is not found!"
        }

@productRoute.post("/create_products")
def createNewProducts():
    return []

