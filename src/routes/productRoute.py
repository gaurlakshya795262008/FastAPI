# Creating the actual Routes with FastAPI using APIRouter

from fastapi import APIRouter

productRoute =  APIRouter()

@productRoute.get("/get_products")
def getAllProducts():
    return []

@productRoute.post("/create_products")
def createNewProducts():
    return []

