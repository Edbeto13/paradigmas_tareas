public class Pokemon {
 
    // Atributos (Definimos el tipo de dato)
 
   private String nombre;
   private String tipo;
   private int hp;
 
 
    // El Constructor
 
    public Pokemon(String nombre, String tipo) {
 
        this.nombre = nombre;
        this.tipo = tipo;
        this.hp = 100; // Valor por defecto
 
    }
 
    // El Método (Recibe otro OBJETO Pokemon como parámetro)
 
    public void atacar(String nombreAtaque, Pokemon enemigo) {
        System.out.println(this.nombre + " usó " + nombreAtaque + " contra " + enemigo.nombre);
    }
 
    public String AtaqueEspecial(String nombreAtaque, Pokemon enemigo) {
        return this.nombre + " usó " + nombreAtaque + " contra " + enemigo.nombre + " y recibió un daño de: " + enemigo.hp;
    }
}