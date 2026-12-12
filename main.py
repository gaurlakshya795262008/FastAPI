# Created the Normal server of FastAPI

from fastapi import FastAPI
from src.routes.productRoute import productRoute


app = FastAPI(
    title="This is the FastAPI Server",
    description="This server is created to make the all the operations related to the FastAPI!"
)

# Creating the route using the FastAPI

@app.get("/home")
def home():
    return{
        "message":"This is the route for the FastAPI with the get request..."
    }


# Integrating the external routes
app.include_router(productRoute,prefix="/product")


#http://localhost:8000/product/get_products
#http://localhost:8000/product/create_products



