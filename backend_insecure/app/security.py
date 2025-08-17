# Simulación insegura (educativo)
def verify_password_plain(plain: str, stored_plain: str) -> bool:
    return plain == stored_plain  # sin hash, solo para el laboratorio
