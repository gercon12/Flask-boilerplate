from flask_restful import Resource
from flask import request
from db import db
from schemas import UserRegisterSchema, UserLoginSchema
from models import UserModel
import bcrypt


class RegisterResource(Resource):
    def post(self):
        try:
            data = request.get_json()
            validated_data = UserRegisterSchema(**data)

            existing_user = UserModel.query.filter_by(email=validated_data.email).first()

            if existing_user:
                return {
                    "msg": "Email ya registrado"
                }, 400

            # Encriptacion de contraseñas bcrypt
            # 01. Vamos a convertir la contraseña a bytes
            bytes_password = validated_data.password.encode('utf-8')
            # 02. Hash de la contraseña
            hashed_password = bcrypt.hashpw(bytes_password, bcrypt.gensalt())
            # 03. Convertimos el hash a string para guardarlo en la base de datos
            final_password = hashed_password.decode('utf-8')

            new_user = UserModel(
                name=validated_data.name,
                last_name=validated_data.last_name,
                email=validated_data.email,
                password=final_password,
                role_id=4

            )
            db.session.add(new_user)
            db.session.commit()
            return {
                "msg": "Usuario registrado exitosamente",
                "user": {
                    "id": new_user.id,
                    "name": new_user.name,
                    "last_name": new_user.last_name,
                    "email": new_user.email,
                    "role_id": new_user.role_id
                }
            }

        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500
        


class LoginResource(Resource):
   def post(self):
      try:
         data = request.get_json()
         validated_data = UserLoginSchema(**data)

         # 01. Validar la existencia del usuario
         user = UserModel.query.filter_by(email=validated_data.email).first()

         if not user:
            return {
               "msg": "Email o password invalido"
            }, 401

         # 02. Validar la contraseña
         bytes_password = validated_data.password.encode("utf-8")
         bytes_hashed_password = user.password.encode("utf-8")
         password_verified = bcrypt.checkpw(bytes_password, bytes_hashed_password)

         if not password_verified:
            return {
               "msg": "Email o password invalido"
            }, 401

         return {
            "msg": "Inicio de sesion exitoso"
         }

      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500

    

# from flask_restful import Resource
# from flask import request
# from db import db
# from schemas import UserRegisterSchema
# from models import UserModel
# import bcrypt


# class RegisterResource(Resource):
#     def post(self):
#         try:
#             data = request.get_json() or {}
#             validated_data = UserRegisterSchema(**data)

#             existing_user = UserModel.query.filter_by(email=validated_data.email).first()
#             if existing_user:
#                 return {"msg": "Email ya registrado"}, 400

#             bytes_password = validated_data.password.encode("utf-8")
#             hashed_password = bcrypt.hashpw(bytes_password, bcrypt.gensalt())
#             final_password = hashed_password.decode("utf-8")

#             new_user = UserModel(
#                 name=validated_data.name,
#                 email=validated_data.email,
#                 password=final_password,
#             )
#             db.session.add(new_user)
#             db.session.commit()

#             return {
#                 "msg": "Usuario registrado exitosamente",
#                 "user": {
#                     "id": new_user.id,
#                     "name": new_user.name,
#                     "email": new_user.email,
#                 },
#             }, 201

#         except Exception as e:
#             db.session.rollback()
#             print("ERROR EN REGISTER:", repr(e))
#             return {"msg": "Hubo un error en el servidor", "error": str(e)}, 500