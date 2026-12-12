from fastapi import FastAPI,Request

app=FastAPI()#this line creates server
from mockdata import products
from dtos import ProductDTO



#our server started on http://127.0.0.1:8000 and this port number is like entry point

@app.get("/")
def home():
    return "welcome to home"
@app.get("/contact")
def contact():
    return "my phone number is 8978279647"
@app.get("/products")
def get_products():
    return products
@app.get("/product/{product_id}")
def get_one_product(product_id:int):
    for i in products:
        if i.get("id")==product_id:
            return i
    return{
        "error":"product not found for this id"
    }

@app.get("/greet")
def greet_user(name:str,age:int):
    return{
        "greet":f"hello {name} how are you and what is your {age} ? "
    }

@app.get("/welcome")
def greet_user(request:Request):
    query_params=dict(request.query_params)
    print(query_params)
    return{
        "greet":f"hello {query_params.get("name")} how are you and what is your {query_params.get("age")} ? "
    }

@app.post("/create_product") #postman
def create_product(product_data:ProductDTO):
    product_data=product_data.model_dump()
    products.append(product_data)

    return {"status":"product created successfully","data":products}

@app.put("/update_product/{product_id}")
def update_product(product_data:ProductDTO,product_id:int):
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id:
            products[index]=product_data.model_dump()
            return {"status":"product updated successfully","products":product_data}

    return{
        "error":"product not found for this id"
    }

@app.delete("/delete_product/{product_id}")
def delete_product(product_id:int):
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id:
            deleted_product=products.pop(index)
            return {"status":"product deleted successfully","product":{deleted_product}}

    return{
        "error":"product not found for this id"
    }