from werkzeug.security import check_password_hash, generate_password_hash

def hashear_password(password):
    return generate_password_hash(password)

def verificar_password(hash_password, password_plana):
    return check_password_hash(hash_password, password_plana)