import os
import jwt
from datetime import datetime, timedelta, timezone
from flask import jsonify
from api import app
from api.models.usuario.usuario import Usuario
from api.utils.decoradores import validar_json

@app.route("/auth/login", methods=["POST"])
@validar_json(Usuario.validar_login)
def login(datos):
    usuario = Usuario.verificar_credenciales(datos["email"], datos["password"])
    #El estándar de JWT dice que sub tiene que ser texto. Por eso el decorador token_requerido hace int(payload["sub"]) al leerlo: es el camino inverso.
    token = jwt.encode(
        {"sub": str(usuario._id),
         "exp": datetime.now(timezone.utc) + timedelta(hours=2)},
        os.getenv("JWT_SECRET"),
        algorithm="HS256",
    )

    return jsonify({"token": token, "usuario": usuario.to_json()}),200