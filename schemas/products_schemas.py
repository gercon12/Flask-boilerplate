from pydantic import BaseModel, Field

#name, code, description, image, brand, size, price, is_active


class ProductSchema(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    code: str = Field(..., min_length=2, max_length=20)
    description: str = Field(..., min_length=5, max_length=500)
    #image: str = Field(..., min_length=5, max_length=500)
    brand: str = Field(..., min_length=2, max_length=100)
    size: str = Field(..., min_length=1, max_length=10)
    price: float = Field(..., gt=0)
    stock: int = Field(..., gt=0)
    is_active: bool = Field(default=True)
    category_id: int = Field(..., gt=0)