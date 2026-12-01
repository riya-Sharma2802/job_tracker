from pydantic import BaseModel

class Product(BaseModel):
    product_name: str
    price: int
    in_stock: bool = True

product = Product(product_name="Keyboard", price="13342")
print(product.model_dump_json())
# product_name='Keyboard' price=13342 in_stock=True