import json

file_path = "src/data/products.json"

def get_all_products():
    with open(file_path,"r") as data:
        return json.load(data)