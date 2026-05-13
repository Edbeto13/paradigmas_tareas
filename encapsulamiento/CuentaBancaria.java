public class CuentaBancaria {
    
    // Atributos privados para aplicar encapsulamiento estricto
    private String titular;
    private String numeroCuenta;
    private double saldo;

    // Constructor que inicializa el estado del objeto
    public CuentaBancaria(String titular, String numeroCuenta) {
        this.titular = titular;
        this.numeroCuenta = numeroCuenta;
        this.saldo = 0.0; // Regla de negocio: saldo inicial nulo
    }

    // Método para ingresar dinero con validación
    public void depositar(double cantidad) {
        if (cantidad < 0) {
            System.out.println("ERROR: No se pueden depositar cantidades negativas.");
        } else {
            this.saldo += cantidad; // Operador de asignación compuesta
            System.out.println("Depósito exitoso. Nuevo saldo: $" + this.saldo);
        }
    }

    // Método para retirar dinero con validación doble
    public void retirar(double cantidad) {
        if (cantidad < 0) {
            System.out.println("ERROR: No se pueden retirar cantidades negativas.");
        } else if (cantidad > this.saldo) {
            System.out.println("ERROR: Fondos insuficientes para retirar $" + cantidad + ". Operación cancelada.");
        } else {
            this.saldo -= cantidad;
            System.out.println("Retiro exitoso. Nuevo saldo: $" + this.saldo);
        }
    }

    // Método accesor (Getter)
    public double consultarSaldo() {
        return this.saldo;
    }

    // Método para visualizar el estado de la cuenta
    public void mostrarDatos() {
        System.out.println("Titular: " + this.titular + " | Cuenta: " + this.numeroCuenta + " | Saldo: $" + this.saldo);
    }
}