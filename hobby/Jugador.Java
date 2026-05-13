import java.util.ArrayList;

public class Jugador {

    // Atributos privados
    private String nombre;
    private PC pc;  // Asociación
    private ArrayList<Juego> bibliotecaJuegos;

    // Constructor
    public Jugador(String nombre, PC pc) {
        this.nombre = nombre;
        this.pc = pc;
        this.bibliotecaJuegos = new ArrayList<>();
    }

    // Métodos
    public void agregarJuegoBiblioteca(Juego juego) {
        bibliotecaJuegos.add(juego);
        System.out.println("Juego añadido a biblioteca: " + juego.getNombre());
    }

    public void iniciarSesion(Juego juego) {
        if (!pc.isEncendida()) {
            pc.encender();
        }
        System.out.println(nombre + " está jugando: " + juego.getNombre());
    }

    public void mostrarPerfil() {
        System.out.println("Jugador: " + nombre);
        System.out.println("=== PC ===");
        pc.mostrarEspecificaciones();

        System.out.println("=== Biblioteca ===");
        for (Juego j : bibliotecaJuegos) {
            j.mostrarDatos();
        }
    }
}
