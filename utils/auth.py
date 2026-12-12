#vamos a crear un decorador de roles
from functools import wraps
from flask_jwt_extended import get_jwt, verify_jwt_in_request

# aqui debes colocar los ids de los roles
Administrador = 1
Operador = 2
Supervisor = 3
usuario = 4

#nuestro decorador se llamara role_required
#@role_required(ADMINISTRADOR)
def role_required(*allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Verificar que el token JWT esté presente y sea válido
            verify_jwt_in_request()
            jwt = get_jwt()
            user_role_id = jwt.get("role_id")

            if user_role_id not in allowed_roles:
                return {"msg": "No tienes permiso para acceder a este recurso"}, 403

            return func(*args, **kwargs)
        return wrapper
    return decorator