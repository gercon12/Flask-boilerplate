from pydantic import BaseModel, Field, EmailStr

#name, lastname, email, document_number, address

class CustomerSchema(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    last_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr = Field(...)
    document_number: str = Field(min_length=5, max_length=20)   
    address: str = Field(min_length=8)
