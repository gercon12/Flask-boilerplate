from flask_restful import Api
from resources import (UserResource, 
                       CategoryResource, 
                       RolesResource, 
                       OneCategoryResource, 
                       ProductResource, 
                       CustomerResource, 
                       RegisterResource,
                       LoginResource)


def register_routes(api: Api):
    api.add_resource(UserResource, "/api/users")
    api.add_resource(CategoryResource, "/api/v1/category")  # Agregar la ruta para CategoriesResource
    api.add_resource(RolesResource, "/api/v1/roles")
    api.add_resource(OneCategoryResource, "/api/v1/category/<int:id>")  # Agregar la ruta para OneCategoryResource
    api.add_resource(ProductResource, "/api/v1/products")  # Agregar la ruta para ProductResource
    api.add_resource(CustomerResource, "/api/v1/customers")  # Agregar la ruta para CustomerResource
    api.add_resource(RegisterResource, "/api/v1/register")  # Agregar la ruta para RegisterResource
    api.add_resource(LoginResource, "/api/v1/login")  # Agregar la ruta para LoginResource
