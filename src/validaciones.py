import re

def correo_valido(correo: str) -> bool:
    """
    Valida un correo electrónico simple.
    """
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(patron, correo) is not None

def documento_valido(documento: str) -> bool:
    """
    Valida que el documento solo tenga números y tenga entre 6 y 15 dígitos.
    """
    return documento.isdigit() and 6 <= len(documento) <= 15
