from flask import request
from db import db
from flask_restful import Resource
from models import CustomerModel
from schemas import CustomerSchema

class CustomerResource(Resource):
    def get(self):
        try:
            customers = CustomerModel.query.all()
            result = []
            for customer in customers:
                result.append(customer.to_json())
            return {
                "msg": "Respuesta exitosa",
                "data": result
            }
        except Exception:
            return{
                "msg": "Hubo un error en el servidor"
            }, 500
        
    def post(self):
        try:
            #capturamos el json que nos envian
            data = request.get_json()
            #validamos los datos
            #keywords arguments (**data) para pasar el diccionario como argumentos de palabras clave
            customer_schema = CustomerSchema(**data)
        
            customer = CustomerModel(
                name=customer_schema.name,
                last_name=customer_schema.last_name,
                email=customer_schema.email,
                document_number=customer_schema.document_number,
                address=customer_schema.address
            )
            db.session.add(customer)
            db.session.commit()
            return {
                "msg": "Cliente creado exitosamente",
                "data": customer.to_json()
            }, 201
        except Exception:
            return{
                "msg": "Hubo un error en el servidor"
            }, 500  