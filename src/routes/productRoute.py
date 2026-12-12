# Creating the actual Routes with FastAPI using APIRouter

from fastapi import APIRouter
from src.utils.utils import get_all_products

productRoute =  APIRouter()

@productRoute.get("/get_products")
def getAllProducts():
    return get_all_products()

#Path param creation
@productRoute.get("/{id}")
def getAllProducts(id:int):
    print(id)
    all_products = get_all_products()
    return id, all_products[id]

@productRoute.post("/create_products")
def createNewProducts():
    return []

