# ==========================================
# 1. Definición de las Clases Base
# ==========================================

class BaseA:
    def metodo_comun(self):
        return "Ejecutando método desde: [Base A]"

class BaseB:
    def metodo_comun(self):
        return "Ejecutando método desde: [Base B]"

# ==========================================
# 2. Definición de las Clases Derivadas
# ==========================================

# El orden importa: Primero busca en BaseA, luego en BaseB
class DerivadaAB(BaseA, BaseB):
    pass  # No añadimos nada nuevo, solo heredamos

# El orden importa: Primero busca en BaseB, luego en BaseA
class DerivadaBA(BaseB, BaseA):
    pass  # No añadimos nada nuevo, solo heredamos

# ==========================================
# 3. Programa Principal (Pruebas)
# ==========================================

if __name__ == "__main__":
    # Instanciamos los objetos
    objeto1 = DerivadaAB()
    objeto2 = DerivadaBA()

    print("--- Demostración de Herencia Múltiple y MRO ---\n")

    # Prueba 1: DerivadaAB
    print("Prueba 1: Objeto de clase DerivadaAB(BaseA, BaseB)")
    print("Resultado:", objeto1.metodo_comun())
    print("MRO de DerivadaAB:", [cls.__name__ for cls in DerivadaAB.__mro__])
    print("-" * 50)

    # Prueba 2: DerivadaBA
    print("Prueba 2: Objeto de clase DerivadaBA(BaseB, BaseA)")
    print("Resultado:", objeto2.metodo_comun())
    print("MRO de DerivadaBA:", [cls.__name__ for cls in DerivadaBA.__mro__])