# Creating the actual Routes with FastAPI using APIRouter

from fastapi import APIRouter, HTTPException
from src.utils.utils import get_all_products

productRoute =  APIRouter()

#Query param
@productRoute.get("/")
def getAllProducts(prod_Id: int | None = None):
    all_products = get_all_products()
    if not prod_Id:
        return all_products

    for prod in all_products:
            if prod["id"] == prod_Id:
                return prod
    raise HTTPException(
            status_code=400,
            detail={"error":"product is not found!"}
        )

#Path param creation
@productRoute.get("/{id}")
def getOneProducts(id:int):
    print(id)
    all_products = get_all_products()
    for prod in all_products:
        if prod["id"] == id:
            return prod
    raise HTTPException(
        status_code=400,
        detail={"error":"product is not found!"}
    )

@productRoute.post("/create_products")
def createNewProducts():
    return []

