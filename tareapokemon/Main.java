public class Main {
 
    public static void main(String[] args) {
 
        // Crear dos pokemons
 
        Pokemon pikachu = new Pokemon("Pikachu", "Eléctrico");
        Pokemon charmander = new Pokemon("Charmander", "Fuego");

        // Pikachu ataca a Charmander
 
        pikachu.atacar("Impactrueno", charmander);
 
        // Charmander ataca a Pikachu
 
        charmander.atacar("Lanzallamas", pikachu);
        pikachu.hp = -9999;
        pikachu.tipo = "Ametralladora"; 
        
    }
 
}