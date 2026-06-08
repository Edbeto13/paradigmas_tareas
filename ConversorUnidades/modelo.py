# modelo.py — Conversor de Unidades
# Este archivo NO debe modificarse.
# Contiene toda la lógica de negocio del conversor.

class Conversor:
    # Diccionario con todas las conversiones disponibles.
    # Cada conversión es una función lambda que recibe un número y devuelve el resultado.
    CONVERSIONES = {
        "Temperatura": {
            "Celsius → Fahrenheit": lambda x: x * 9/5 + 32,
            "Fahrenheit → Celsius": lambda x: (x - 32) * 5/9,
            "Celsius → Kelvin":     lambda x: x + 273.15,
            "Kelvin → Celsius":     lambda x: x - 273.15,
        },
        "Distancia": {
            "Kilómetros → Millas":  lambda x: x * 0.621371,
            "Millas → Kilómetros":  lambda x: x * 1.60934,
            "Metros → Pies":        lambda x: x * 3.28084,
            "Pies → Metros":        lambda x: x / 3.28084,
        },
        "Peso": {
            "Kilogramos → Libras":  lambda x: x * 2.20462,
            "Libras → Kilogramos":  lambda x: x / 2.20462,
            "Gramos → Onzas":       lambda x: x * 0.035274,
            "Onzas → Gramos":       lambda x: x / 0.035274,
        },
    }

    def obtener_categorias(self):
        """Devuelve la lista de categorías disponibles."""
        return list(self.CONVERSIONES.keys())

    def obtener_tipos(self, categoria):
        """Devuelve los tipos de conversión de una categoría."""
        return list(self.CONVERSIONES[categoria].keys())

    def convertir(self, categoria, tipo, valor):
        """
        Realiza la conversión y devuelve el resultado redondeado a 4 decimales.
        Devuelve None si el valor no es un número válido.
        """
        try:
            numero = float(valor)
            resultado = self.CONVERSIONES[categoria][tipo](numero)
            return round(resultado, 4)
        except (ValueError, KeyError):
            return None
