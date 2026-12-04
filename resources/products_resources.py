from flask import request
from flask_restful import Resource
from db import db
from models import ProductModel

class ProductResource(Resource):
    def post(self):
        try:
            data = request.form
            new_product = ProductModel(
                name=data["name"],
                description=data.get("description"),
                price=data["price"],
                stock=data["stock"],
                category_id=data["category_id"]
            )
            db.session.add(new_product)
            db.session.commit()
            return {
                "msg": "Producto creado exitosamente",
                "data": new_product.to_json()
            }, 201
        except Exception:
            db.session.rollback()
            return {
                "msg": "Hubo un error en el servidor"
            }, 500