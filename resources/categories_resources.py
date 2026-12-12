#Siempre vas a importar
from flask_restful import Resource
from sqlalchemy import delete # esto siempre se importa
from db import db #esto siempre se importa
from flask import request #esto siempre se importa
from schemas import CategorySchema #importamos el schema de la categoria
from pydantic import ValidationError #importamos la libreria de validacion de datos
from models import CategoryModel #importamos el modelo de la categoria
#from flask_jwt_extended import jwt_required #importamos la libreria de jwt para proteger las rutas
from utils import role_required, Administrador, Operador, Supervisor, usuario #importamos el decorador de roles y los ids de los roles

# Para crear tu resource(controlador)
class CategoryResource(Resource):
    def post(self):
    
        try:
            #Obtener los datos del request y validarlos con el schema
            data = request.get_json()
            validated_data = CategorySchema(name=data["name"])
            new_category = CategoryModel(name=validated_data.name)

            # Guardar la nueva categoría en la base de datos
            db.session.add(new_category)
            db.session.commit()

            return {"message": "Categoria creada exitosamente"}, 201

        except ValidationError as e:
            return {"error": e.errors()}, 400
        except Exception:
            db.session.rollback()
            return {"error": "Ha ocurrido un error en la categoria"}, 500

    #@jwt_required()  # Protege la ruta con JWT
    @role_required(usuario)  # Protege la ruta con roles
    def get(self):
        try:
            categories = CategoryModel.query.filter_by(is_active=True)
            result = []
            for category in categories:
                result.append(category.to_json())
            return {
                "msg": "Respuesta exitosa",
                "data": result
            }
        except Exception:
            return{
                "msg": "Hubo un error en el servidor"
            }, 500

class OneCategoryResource(Resource):
    def get(self, id):
        try:
            #one_category = CategoryModel.query.get(id)
            one_category = CategoryModel.query.filter_by(id=id, is_active=True).first()
            if one_category is None:
                return {
                    "msg": "No se encontro la categoria"
                }, 404
            return one_category.to_json()
        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500

    def delete(self, id):
        try:
            one_category = CategoryModel.query.get(id)
            if one_category is None:
                return {
                    "msg": "No se encontro la categoria"
                }, 404
            one_category.is_active = False
            db.session.commit()
            return {
                "msg": "Categoria eliminada exitosamente"
            } 
        except Exception:
            db.session.rollback()
            return {
                "msg": "Hubo un error en el servidor"
            }, 500

    def put(self, id):
        try:
            one_category = CategoryModel.query.get(id)
            if not one_category:
                return {
                    "msg": "No se encontro la categoria"
                }, 404
            data = request.get_json() #capturamos el json que nos envian
            validated_data = CategorySchema(name=data["name"]) # validada
            one_category.name = validated_data.name #actualizacion
            db.session.commit()
            return {
                "msg": "Categoria actualizada exitosamente"
            }
        except ValidationError as e:
            return {"error": e.errors()}, 400           
        except Exception:
            db.session.rollback()
            return {
                "msg": "Hubo un error en el servidor"
            }, 500 

        