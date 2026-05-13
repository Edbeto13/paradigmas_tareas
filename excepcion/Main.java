
public class Main {
    public static void main(String[] args) {
        // Instanciamos el almacén con un stock inicial
        Almacen miAlmacen = new Almacen("Monitores", 10);

        // Delimitamos la región de código susceptible a fallos
        try {
            System.out.println("--- Intento 1 ---");
            miAlmacen.retirarProducto(4); // Operación válida

            System.out.println("\n--- Intento 2 ---");
            miAlmacen.retirarProducto(8); // Esto desencadenará la excepción

            // Esta línea jamás se ejecutará porque el flujo se aborta arriba
            System.out.println("Esta línea no se imprimirá.");

        } catch (InventarioInsuficienteException e) {
            // Lógica de contingencia, interceptando nuestro fallo específico
            System.out.println("TRANSACCIÓN DENEGADA: " + e.getMessage());
        }
    }
}