
public class InventarioInsuficienteException extends Exception {
    
    // Constructor que recibe el mensaje de diagnóstico
    public InventarioInsuficienteException(String mensaje) {
        super(mensaje); // Transfiere el mensaje a la superclase Exception
    }
}