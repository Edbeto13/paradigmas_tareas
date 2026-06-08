import tkinter as tk
from tkinter import ttk


class TermometroCanvas(tk.Canvas):
    """
    Termómetro vertical simple basado en Canvas.
    Permite visualizar un valor numérico dentro de un rango.
    Incluye escala numérica, título y barra dinámica que refleja el valor actual.
    """
    def __init__(self, master, min_val=-30, max_val=50, titulo="°C", **kwargs):
        super().__init__(master, width=100, height=320, bg="white", highlightthickness=1, **kwargs)

        self.min_val = min_val
        self.max_val = max_val
        self.valor_actual = min_val
        self.titulo = titulo

        self._dibujar_titulo()
        self._dibujar_escala()
        self._dibujar_columna()

    def _dibujar_titulo(self):
        """Dibuja el título (unidad) en la parte superior del termómetro."""
        self.create_text(50, 15, text=self.titulo, font=("Noto Sans", 11, "bold"))

    def _dibujar_escala(self):
        """Dibuja la escala numérica a la izquierda del termómetro."""
        for t in range(self.min_val, self.max_val + 1, 10):
            y = self._valor_a_y(t)
            self.create_text(25, y, text=str(t), font=("Noto Sans", 9))

    def _dibujar_columna(self):
        """Crea la columna del termómetro (barra roja dinámica)."""
        self.columna = self.create_rectangle(
            60, self._valor_a_y(self.min_val),
            80, self._valor_a_y(self.valor_actual),
            fill="red"
        )

    def _valor_a_y(self, valor):
        """Convierte un valor numérico a coordenada Y en el Canvas."""
        h = 260
        return 40 + (self.max_val - valor) * (h / (self.max_val - self.min_val))

    def actualizar(self, nuevo_valor):
        """
        Actualiza la columna del termómetro basándose en el nuevo valor.
        Realiza validación de tipo y restricción de rango.
        """
        try:
            nuevo_valor = float(nuevo_valor)
        except ValueError:
            return

        # Restricción de rango: asegura que el valor esté dentro de los límites
        if nuevo_valor < self.min_val:
            nuevo_valor = self.min_val
        if nuevo_valor > self.max_val:
            nuevo_valor = self.max_val

        self.valor_actual = nuevo_valor

        # Redibujar columna con nuevas coordenadas
        self.coords(
            self.columna,
            60, self._valor_a_y(self.min_val),
            80, self._valor_a_y(self.valor_actual)
        )


class Vista(ttk.Frame):
    """
    Clase que encapsula los componentes de la interfaz de usuario.
    Aplica los conceptos de interfaces gráficas y jerarquía de contenedores.
    """
    def __init__(self, master):
        # Inicialización del contenedor secundario con padding de diseño
        super().__init__(master, padding=20)
        self.master = master
        self.pack(fill="both", expand=True)
        
        self._inicializar_componentes()

    def _inicializar_componentes(self):
        # --- FILA 0: Categoría ---
        lbl_categoria = ttk.Label(self, text="Categoría:", font=("Noto Sans", 11, "bold"))
        lbl_categoria.grid(row=0, column=0, sticky="w", padx=5, pady=8)
        
        # TODO 1: Crear ttk.Combobox para categoría
        self.combo_categoria = ttk.Combobox(self, state='readonly', width=28, font=("Noto Sans", 10))
        self.combo_categoria.grid(row=0, column=1, sticky="ew", padx=5, pady=8)

        # --- FILA 1: Tipo de Conversión ---
        lbl_tipo = ttk.Label(self, text="Conversión:", font=("Noto Sans", 11, "bold"))
        lbl_tipo.grid(row=1, column=0, sticky="w", padx=5, pady=8)
        
        # TODO 2: Crear ttk.Combobox para tipo de conversión
        self.combo_tipo = ttk.Combobox(self, state='readonly', width=28, font=("Noto Sans", 10))
        self.combo_tipo.grid(row=1, column=1, sticky="ew", padx=5, pady=8)

        # --- FILA 2: Entrada del Valor ---
        lbl_valor = ttk.Label(self, text="Ingresa Valor:", font=("Noto Sans", 11, "bold"))
        lbl_valor.grid(row=2, column=0, sticky="w", padx=5, pady=8)
        
        self.entry_valor = ttk.Entry(self, width=30, font=("Noto Sans", 11))
        self.entry_valor.grid(row=2, column=1, sticky="ew", padx=5, pady=8)
        self.entry_valor.focus()  # Pone el foco inicial en este campo para facilitar la escritura

        # --- FILA 3: Botón de Acción ---
        # TODO 4: Crear ttk.Button 'Convertir'
        self.btn_convertir = ttk.Button(self, text='Convertir', command=self._accion_convertir)
        self.btn_convertir.grid(row=3, column=0, columnspan=2, sticky="nsew", padx=5, pady=15)

        # --- FILA 4: Etiqueta de Resultados ---
        # Componente clásico tk.Label para poder manipular libremente la propiedad 'fg' (foreground color)
        self.label_resultado = tk.Label(
            self, 
            text="Esperando datos...", 
            font=("Noto Sans", 12, "italic"),
            bg=self.master.cget("bg"), # Mantiene la consistencia del color de fondo de la app
            fg="#64748b"               # Color gris pizarra inicial (Slate 500)
        )
        self.label_resultado.grid(row=4, column=0, columnspan=2, sticky="ew", padx=5, pady=10)

        # --- FILA 5: Termómetros ---
        # Contenedor para los dos termómetros lado a lado
        frame_termos = ttk.Frame(self)
        frame_termos.grid(row=5, column=0, columnspan=2, pady=20)

        # Termómetro Celsius (muestra el valor ingresado directamente)
        self.termometro_c = TermometroCanvas(frame_termos, min_val=-30, max_val=50, titulo="Celsius (°C)")
        self.termometro_c.grid(row=0, column=0, padx=20)

        # Termómetro Fahrenheit (muestra la conversión automática)
        self.termometro_f = TermometroCanvas(frame_termos, min_val=-20, max_val=120, titulo="Fahrenheit (°F)")
        self.termometro_f.grid(row=0, column=1, padx=20)

        # Configuración adaptativa de columnas para redimensionamiento armónico
        self.columnconfigure(1, weight=1)

    def mostrar_resultado(self, texto, es_error=False):
        """
        TODO 5: Completar mostrar_resultado() con .config()
        Actualiza de forma dinámica la etiqueta de salida modificando su texto y color
        según el estado de la conversión aritmética.
        """
        color_final = '#ef4444' if es_error else '#0284c7' # Rojo o Azul Celeste 
        
        # Uso del método de configuración de opciones de Tkinter
        self.label_resultado.config(text=texto, fg=color_final)

    def _accion_convertir(self):
        """
        Acción del botón Convertir: actualiza ambos termómetros.
        Si la categoría es Temperatura, sincroniza ambos termómetros visual y numéricamente.
        """
        valor = self.entry_valor.get().strip()

        # Actualizar termómetro Celsius con el valor ingresado
        self.termometro_c.actualizar(valor)

        # Convertir a Fahrenheit y actualizar el segundo termómetro
        try:
            valor_c = float(valor)
            valor_f = valor_c * 9/5 + 32
            self.termometro_f.actualizar(valor_f)
        except ValueError:
            # Si no es un número válido, limpiar el termómetro Fahrenheit
            self.termometro_f.actualizar(self.termometro_f.min_val)
