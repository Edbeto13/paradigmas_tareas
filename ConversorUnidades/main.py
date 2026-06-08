# main.py — Conversor de Unidades
# Director de orquesta: crea los tres componentes y los conecta.
# Este archivo NO debe modificarse.

import sys
import os
from pathlib import Path

# Agregar la raíz del proyecto al sys.path para permitir importaciones absolutas
# Esto permite ejecutar el script desde cualquier ubicación
proyecto_root = str(Path(__file__).parent.parent.parent.parent)
if proyecto_root not in sys.path:
    sys.path.insert(0, proyecto_root)

import tkinter as tk
from Paradigmas.Tarea2.ConversorUnidades.modelo import Conversor
from Paradigmas.Tarea2.ConversorUnidades.vista import Vista
from Paradigmas.Tarea2.ConversorUnidades.controlador import Controlador


def main():
    ventana = tk.Tk()

    modelo      = Conversor()
    vista       = Vista(ventana)
    _controlador = Controlador(modelo, vista)

    ventana.mainloop()

if __name__ == "__main__":
    main()
