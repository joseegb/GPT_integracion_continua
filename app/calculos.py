"""Funciones auxiliares añadidas SIN tests para la prueba de cobertura (4.1)."""


def aplicar_descuento(precio: float, porcentaje: float) -> float:
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("Porcentaje no valido")
    descuento = precio * porcentaje / 100
    return round(precio - descuento, 2)


def calcular_iva(precio: float, tipo: float = 21.0) -> float:
    if precio < 0:
        raise ValueError("Precio negativo")
    iva = precio * tipo / 100
    return round(precio + iva, 2)


def total_carrito(precios: list[float]) -> float:
    total = 0.0
    for precio in precios:
        if precio < 0:
            raise ValueError("Precio negativo")
        total += precio
    return round(total, 2)


def categoria_precio(precio: float) -> str:
    if precio < 10:
        return "barato"
    if precio < 100:
        return "medio"
    return "caro"