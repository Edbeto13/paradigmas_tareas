public class Main {
    
    public static void main(String[] args) {
        
        // Instanciación de objetos independientes en memoria
        CuentaBancaria cuentaAlice = new CuentaBancaria("Alice", "001-A");
        CuentaBancaria cuentaBob = new CuentaBancaria("Bob", "002-B");

        System.out.println("--- Operaciones de la Cuenta 1 ---");
        // Depósito válido
        cuentaAlice.depositar(1000.0);
        
        // Intento de "hackeo" (depósito negativo)
        cuentaAlice.depositar(-500.0);
        
        // Retiro válido
        cuentaAlice.retirar(200.0);
        
        // Sobregiro (retiro mayor al saldo)
        cuentaAlice.retirar(5000.0);

        System.out.println("\n--- Operaciones de la Cuenta 2 ---");
        // Operación en la cuenta secundaria para demostrar independencia
        cuentaBob.depositar(350.0);

        System.out.println("\n--- Estado Final de las Cuentas ---");
        // Imprimir los datos finales para comprobar el encapsulamiento
        cuentaAlice.mostrarDatos();
        cuentaBob.mostrarDatos();
    }
}