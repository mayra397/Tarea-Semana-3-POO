
def registrar_mascota():
    """
    Función encargada de solicitar los datos de la mascota por teclado.
    Retorna un diccionario con la información recolectada.
    """
    print("--- REGISTRO DE MASCOTA ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    
    
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            break
        except ValueError:
            print("Por favor, ingrese un número válido para la edad.")
            
   
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota

def mostrar_informacion(mascota):
    """
    Función encargada de recibir los datos de una mascota y mostrarlos
    de forma organizada en la pantalla.
    """
    print("\n===============================")
    print("    INFORMACIÓN DE LA MASCOTA  ")
    print("===============================")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("===============================\n")


if __name__ == "__main__":
  
    datos_mascota = registrar_mascota()
   
    mostrar_informacion(datos_mascota)