class Controlador:
    """
    Coordinador de eventos y lógica intermedia de la arquitectura MVC.
    Administra los tres mecanismos obligatorios de detección de eventos.
    """
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        
        self._cargar_datos_iniciales()
        self._conectar_eventos_y_handlers()

    def _cargar_datos_iniciales(self):
        # Extraer las categorías disponibles directo del Modelo e inyectarlas al Combobox
        categorias = self.modelo.obtener_categorias()
        self.vista.combo_categoria['values'] = categorias
        self.vista.combo_categoria.current(0) # Selecciona la primera opción por defecto
        
        # Forzar la primera carga sincrónica del tipo de conversión
        self._actualizar_tipos(None)

    def _conectar_eventos_y_handlers(self):
        # TODO 6: Registrar <<ComboboxSelected>> con bind()
        # Escucha eventos virtuales cuando el usuario modifica la selección de categoría
        self.vista.combo_categoria.bind('<<ComboboxSelected>>', self._actualizar_tipos)
        
        # TODO 7: Conectar btn_convertir con command=
        # Invocación tradicional síncrona pasando la referencia de la función sin paréntesis
        self.vista.btn_convertir.config(command=self.convertir)
        
        # TODO 8: Registrar <Return> en entry_valor con bind()
        # Enlace del teclado físico (tecla Enter). Usamos una expresión lambda para mitigar
        # el paso obligatorio del objeto Event descriptor hacia un método plano sin argumentos
        self.vista.entry_valor.bind('<Return>', lambda event: self.convertir())

    def _actualizar_tipos(self, event):
        """
        TODO 9: Completar _actualizar_tipos() — obtener y cargar tipos
        Actualiza el sub-catálogo del segundo Combobox basándose en la opción del primero.
        """
        categoria_seleccionada = self.vista.combo_categoria.get()
        
        # Llamar al modelo para extraer los tipos específicos correspondientes
        tipos_disponibles = self.modelo.obtener_tipos(categoria_seleccionada)
        
        # Cargar opciones en el widget y restablecer el índice al elemento inicial
        self.vista.combo_tipo['values'] = tipos_disponibles
        self.vista.combo_tipo.current(0)

    def convertir(self):
        """
        TODO 10: Completar convertir() — llamar al modelo y mostrar resultado
        Handler centralizado que valida la entrada, procesa el cálculo y despacha la respuesta visual.
        También actualiza los termómetros si la categoría es Temperatura.
        """
        # Captura de datos atómica desde la UI
        valor_crudo = self.vista.entry_valor.get().strip()
        categoria = self.vista.combo_categoria.get()
        tipo_conversion = self.vista.combo_tipo.get()

        # Bloque de validación y control de errores sintácticos
        if not valor_crudo:
            self.vista.mostrar_resultado("Error: El campo de texto no puede estar vacío.", es_error=True)
            return

        try:
            # Coerción explícita de tipos a punto flotante
            valor_numérico = float(valor_crudo)
            
            # Ejecución de la operación lógica delegada en el Modelo
            resultado_conversion = self.modelo.convertir(categoria, tipo_conversion, valor_numérico)

            if resultado_conversion is None:
                self.vista.mostrar_resultado("Error: No se pudo realizar la conversión.", es_error=True)
                return
            
            # Formateo de salida limpia con precisión sutil
            texto_resultado = f"Resultado: {valor_numérico:g} -> {resultado_conversion:g}"
            self.vista.mostrar_resultado(texto_resultado, es_error=False)
            
            # Actualizar termómetros si la categoría es Temperatura
            if categoria == "Temperatura":
                self._actualizar_termometros(valor_numérico)
            
        except ValueError:
            # Intercepta cadenas de texto o caracteres inválidos ingresados por el usuario
            self.vista.mostrar_resultado("Error Sintáctico: Ingresa un número válido.", es_error=True)

    def _actualizar_termometros(self, valor_celsius):
        """
        Actualiza ambos termómetros con la conversión automática.
        Si el valor está en Celsius, lo muestra en ambos termómetros.
        El termómetro Fahrenheit se actualiza con la conversión automática.
        """
        # Actualizar termómetro Celsius
        self.vista.termometro_c.actualizar(valor_celsius)
        
        # Convertir a Fahrenheit y actualizar segundo termómetro
        valor_fahrenheit = valor_celsius * 9/5 + 32
        self.vista.termometro_f.actualizar(valor_fahrenheit)