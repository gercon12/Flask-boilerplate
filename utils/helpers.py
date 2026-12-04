# Este archivo es para crear funciones auxiliares que se reusan
# en varias partes de la aplicación.
#
# Por ejemplo:
#   - formatear respuestas
#   - validaciones comunes
#   - lógica que se repite en varios resources


# def paginate(query, page=1, per_page=10):
#     items = query.paginate(page=page, per_page=per_page, error_out=False)
#     return {
#         "total": items.total,
#         "page": items.page,
#         "per_page": items.per_page,
#         "pages": items.pages,
#         "data": [
#             {"id": item.id, **{c.name: getattr(item, c.name) for c in item.__table__.columns if c.name != "id"}}
#             for item in items.items
#         ],
#     }

# import cloudinary
# import cloudinary.uploader
# import cloudinary.utils
# import os

# class CloudinaryHelper:
#     def __init__(self):
#         cloudinary.config(
#             cloud_name = os.getenv("CLOUD_NAME"),
#             api_key = os.getenv("API_KEY"),
#             api_secret = os.getenv("API_SECRET"),    
#             secure = True  # Establecer secure en True para usar HTTPS
        
#         )

#     def upload_images(self, file, folder="products"):
#         try:
#             response = cloudinary.uploader.upload(file, folder=folder)
#             secure_url = response.get("secure_url")
#             public_id = response.get("public_id")
#             return {"secure_url": secure_url, "public_id": public_id}
#         except Exception:
#             print("Error al subir la imagen a Cloudinary")
#             return None

#     def delete_image(self, public_id):
#         try:
#             cloudinary.uploader.destroy(public_id)
#             return True
#         except Exception:
#             print("Error al eliminar la imagen de Cloudinary")
#             return False

#     def get_full_url(self, public_id):
#         try:
#             url = cloudinary.utils.cloudinary_url(public_id, secure=True)
#             return url[0]  # El primer elemento de la tupla es la URL completa
#         except Exception:
#             print("Error al obtener la URL completa de la imagen")
#             return None
    

import cloudinary
import cloudinary.uploader
import cloudinary.utils
import os

class CloudinaryHelper:
   # Configurar la conexion
    def __init__(self):
        cloudinary.config(
            cloud_name = os.getenv("CLOUD_NAME"),
            api_key = os.getenv("API_KEY"),
            api_secret = os.getenv("API_SECRET"),
            secure=True
        )

    def upload_images(self, file, folder="products"):
        try:
           # Subida de la imagen
           response = cloudinary.uploader.upload(file, folder=folder)
           secure_url = response.get("secure_url")
           public_id = response.get("public_id")
           return secure_url, public_id
        except Exception:
            print("ERROR DE CLOUDINARY - No se pudo subir el archivo")
            return None

    def delete_image(self, public_id):
        try:
            cloudinary.uploader.destroy(public_id)
            return True
        except Exception:
            return False

    # products/ronaldo.jpg
    # https://res.cloudinary.com/db16m1hsce/imag/upload/v1/products/ronaldo.jpg
    def get_full_url(self, public_id):
        try:
            secure_url = cloudinary.utils.cloudinary_url(public_id, secure=True)
            return secure_url[0]
        except Exception:
            return None