
public class Almacen {
    private String producto;
    private int cantidadDisponible;

    public Almacen(String producto, int cantidadDisponible) {
        this.producto = producto;
        this.cantidadDisponible = cantidadDisponible;
    }

    // El método utiliza 'throws' para propagar formalmente la anomalía
    public void retirarProducto(int cantidadDeseada) throws InventarioInsuficienteException {
        
        if (cantidadDeseada > this.cantidadDisponible) {
            // Se interrumpe el flujo y se lanza explícitamente la excepción
            throw new InventarioInsuficienteException("No hay suficiente stock de " 
                + this.producto + ". Solicitado: " + cantidadDeseada 
                + ", Disponible: " + this.cantidadDisponible);
        }

        // Si la validación es exitosa, se modifica el estado del objeto
        this.cantidadDisponible -= cantidadDeseada;
        System.out.println("Retiro exitoso. Stock restante de " + this.producto + ": " + this.cantidadDisponible);
    }
}