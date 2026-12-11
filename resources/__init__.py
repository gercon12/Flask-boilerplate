# Acá se importan todos los resources para que el router los use.
# Cada vez que crees un resource nuevo, importalo acá.
from .userResource import UserResource # Importar RegisterResource
from .categories_resources import CategoryResource, OneCategoryResource  # Importar CategoriesResource
from .roles_resources import RolesResource  # Importar RolesResource
from .products_resources import ProductResource  # Importar ProductResource
from .customers_resources import CustomerResource  # Importar CustomerResource
from .users_resources import RegisterResource, LoginResource  # Importar RegisterResource and LoginResource
