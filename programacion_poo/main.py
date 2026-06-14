
from mascota import Mascota

if __name__ == "__main__":
    print("--- SISTEMA DE GESTIÓN DE MASCOTAS (POO) ---\n")
    
    
    mascota1 = Mascota("Luna", "Perro", 3)
    
    
    mascota2 = Mascota("Michi", "Gato", 2)
    
   
    print("Datos de la Primera Mascota:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    print("-" * 40)
    

    print("Datos de la Segunda Mascota:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    print("-" * 40)