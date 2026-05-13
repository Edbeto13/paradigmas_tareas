import java.util.ArrayList;

public class PC {

    // Atributos privados
    private String cpu;
    private int ramGB;
    private int almacenamientoGB;
    private GPU gpu;  // Composición REAL
    private boolean encendida;
    private ArrayList<Juego> juegosInstalados;

    // Constructor con COMPOSICIÓN: la PC construye su propia GPU
    public PC(String cpu, int ramGB, int almacenamientoGB,
              String marcaGPU, String modeloGPU, int vramGB, int consumoW) {

        this.cpu = cpu;
        this.ramGB = ramGB;
        this.almacenamientoGB = almacenamientoGB;

        // Aquí ocurre la composición real
        this.gpu = new GPU(marcaGPU, modeloGPU, vramGB, consumoW);

        this.encendida = false;
        this.juegosInstalados = new ArrayList<>();
    }

    // Métodos
    public void encender() {
        encendida = true;
        System.out.println("PC encendida.");
    }

    public void apagar() {
        encendida = false;
        System.out.println("PC apagada.");
    }

    public void instalarJuego(Juego juego) {
        juegosInstalados.add(juego);
        System.out.println("Juego instalado: " + juego.getNombre());
    }

    public void mostrarEspecificaciones() {
        System.out.println("CPU: " + cpu);
        System.out.println("RAM: " + ramGB + "GB");
        System.out.println("Almacenamiento: " + almacenamientoGB + "GB");
        gpu.mostrarInfo();
    }

    // Getters
    public boolean isEncendida() { return encendida; }
    public ArrayList<Juego> getJuegosInstalados() { return juegosInstalados; }
}
