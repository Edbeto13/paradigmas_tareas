public class Main {
    public static void main(String[] args) {

        // 1. Crear PC con composición real
        PC pc = new PC(
                "Ryzen 5 5600",
                16,
                500,
                "AMD", "RX 6650 XT", 8, 180
        );

        // 2. Crear juegos
        Juego valorant = new Juego("Valorant", "Shooter", "GPU media");
        Juego cyberpunk = new Juego("Cyberpunk 2077", "RPG", "GPU alta");
        Juego minecraft = new Juego("Minecraft", "Sandbox", "GPU baja");

        // 3. Instalar juegos en la PC
        pc.instalarJuego(valorant);
        pc.instalarJuego(cyberpunk);

        // 4. Crear jugador
        Jugador jugador = new Jugador("Edson", pc);

        // 5. Agregar juegos a la biblioteca del jugador
        jugador.agregarJuegoBiblioteca(valorant);
        jugador.agregarJuegoBiblioteca(cyberpunk);
        jugador.agregarJuegoBiblioteca(minecraft);

        // 6. Simular sesión de juego
        jugador.iniciarSesion(cyberpunk);

        // 7. Mostrar perfil completo
        jugador.mostrarPerfil();
    }
}
