import os
import uuid
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv

load_dotenv()
from api.utils.excepciones_auth import TokenInvalidoError
_SECRET = os.getenv("JWT_SECRET")
if not _SECRET or len(_SECRET) < 32:
    raise RuntimeError("JWT_SECRET debe estar definida y tener al menos 32 caracteres")


ALGORITMO = "HS256"
ISSUER = os.getenv("JWT_ISSUER", "proyecto-informatico-api")
EXPIRA_MINUTOS = int(os.getenv("JWT_EXPIRA_MINUTOS", 30))


def generar_token(usuario_id):
    ahora = datetime.now(timezone.utc)
    payload = {
        "sub": str(usuario_id),
        "iss": ISSUER,
        "iat": ahora,
        "exp": ahora + timedelta(minutes=EXPIRA_MINUTOS),
        "jti": uuid.uuid4().hex,    
    }
    token = jwt.encode(payload, _SECRET, algorithm=ALGORITMO)
    return token, EXPIRA_MINUTOS * 60


def verificar_token(token):
    try:
        claims = jwt.decode(
            token,
            _SECRET,
            algorithms=[ALGORITMO],
            issuer=ISSUER,
            options={"require": ["exp", "iat", "sub"]}
        )
    except jwt.ExpiredSignatureError:
        raise TokenInvalidoError("El token ha expirado") from None
    except jwt.InvalidTokenError:
        raise TokenInvalidoError("Token inválido") from None
    return {"id": int(claims["sub"])}
