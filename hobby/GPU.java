public class GPU {

    // Atributos privados
    private String marca;
    private String modelo;
    private int vramGB;
    private int consumoW;

    // Constructor
    public GPU(String marca, String modelo, int vramGB, int consumoW) {
        this.marca = marca;
        this.modelo = modelo;
        this.vramGB = vramGB;
        this.consumoW = consumoW;
    }

    // Getters y Setters
    public String getMarca() { return marca; }
    public void setMarca(String marca) { this.marca = marca; }

    public String getModelo() { return modelo; }
    public void setModelo(String modelo) { this.modelo = modelo; }

    public int getVramGB() { return vramGB; }
    public void setVramGB(int vramGB) { this.vramGB = vramGB; }

    public int getConsumoW() { return consumoW; }
    public void setConsumoW(int consumoW) { this.consumoW = consumoW; }

    // Método
    public void mostrarInfo() {
        System.out.println("GPU: " + marca + " " + modelo +
                           " | VRAM: " + vramGB + "GB" +
                           " | Consumo: " + consumoW + "W");
    }
}
