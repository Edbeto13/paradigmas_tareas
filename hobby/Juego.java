public class Juego {

    // Atributos privados
    private String nombre;
    private String genero;
    private int horasJugadas;
    private String requisitosGPU;

    // Constructor
    public Juego(String nombre, String genero, String requisitosGPU) {
        this.nombre = nombre;
        this.genero = genero;
        this.requisitosGPU = requisitosGPU;
        this.horasJugadas = 0;
    }

    // Getters y Setters
    public String getNombre() { return nombre; }
    public void setNombre(String nombre) { this.nombre = nombre; }

    public String getGenero() { return genero; }
    public void setGenero(String genero) { this.genero = genero; }

    public int getHorasJugadas() { return horasJugadas; }

    public String getRequisitosGPU() { return requisitosGPU; }
    public void setRequisitosGPU(String requisitosGPU) { this.requisitosGPU = requisitosGPU; }

    // Métodos
    public void registrarHoras(int horas) {
        this.horasJugadas += horas;
    }

    public void mostrarDatos() {
        System.out.println("Juego: " + nombre +
                           " | Género: " + genero +
                           " | Horas jugadas: " + horasJugadas +
                           " | Requisitos GPU: " + requisitosGPU);
    }
}
