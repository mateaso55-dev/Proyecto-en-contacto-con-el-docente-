#JUEGO DEL AHORCADO 
#UNIVERSIDAD INTERNACIONAL DEL ECUADOR 
#ESTUDIANTE: MATEO ALVAREZ
#DOCENTE: ESTEFENIA HEREDIA
#INGENIERIA EN CIBERSEGURIDAD 
#LOGICA DE PROGRAMACION
#PROYECTO EN CONTACTO CON DOCENTE
import random
palabras=[
    "VIRUS", 
    "MALWARE", 
    "PISHING",
    "FIREWALL",
    "CIFRADO",
    "RANSOMWARE",
    "TROYANO",
    "SPYWARE",
    "ANITIRUS",
    "HACKER",
    "PRIVACIDAD",
    "RESPALDO",
    "AUNTENTICACION",
    "VULNERABILIDAD",
    "CRIPTOGRAFIA"
]
significados=[
    "Programa que se copia a sí mismo y daña archivos o sistemas.",
    "Cualquier software creado con fines maliciosos.",
    "Engaño por correo o mensaje para robar datos o contraseñas.",
    "Barrera que filtra el tráfico de red: permite el seguro y bloquea el peligroso.",
    "Proceso de convertir información en un código ilegible sin la clave.",
    "Malware que secuestra archivos y pide un rescate para liberarlos.",
    "Programa que parece inofensivo pero esconde una función maliciosa.",
    "Software que espía la actividad del usuario sin su permiso.",
    "Programa que detecta y elimina software malicioso.",
    "Persona experta en sistemas; puede actuar de forma ética o no.",
    "Derecho a controlar quién accede a tu información personal.",
    "Copia de seguridad de la información para recuperarla si se pierde.",
    "Comprobar que un usuario es quien dice ser (por ejemplo, con 2FA).",
    "Debilidad de un sistema que un atacante puede aprovechar.",
    "Ciencia que estudia técnicas para proteger la información.",
]
 #DIBUJOS DEL AHORCADO
dibujos = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]
cantidad_de_errores_permitidos=len(dibujos)-1
#MARCADORES DE LA SESION
numero_de_victorias=0
numero_de_derrotas=0
toal_de_puntos=0
#MENU PRINCIPAL
print("/"*80)
print(" BIENVENIDO AL JUEGO DEL AHORCADO (por mateo alvarez)")
print("/"*80)

salir= False

while not salir:
    print("========MENU PRINCIPAL=========")
    print("1. Jugar")
    print("2. ver instrucciones")
    print("3. ver puntaje")
    print("4. salir")
    opcion=input("elige una opcion dentro del rango permitido(1-4)")
    
    if opcion == "1":
        indice=random.randit(0, len(palabras) - 1)
        palabra = palabras[indice]
        
        letras_correctas=[]
        letras_falladas={}
        errores=0
        gano=False
        
        print("Nueva ronda. La palabra contiene", len(palabra), "letras.")
        
        #Bucle de repetitivo de la ronda: solo termina si gana o si el numero de intentos llega a 0
        while errores<cantidad_de_errores_permitidos and not gano:
            print(dibujos[errores])
            oculta=""
            for letra in palabra:
                if letra in letras_correctas:
                    oculta=oculta+letra+" "
                else:
                        oculta=oculta+"_ "
            print("palabra",oculta)
            #moestrar letras falladas
            if len(letras_falladas)>0:
                print("letras falladas;"," ".join(letras_falladas))
            print("intentos restantes:", cantidad_de_errores_permitidos-errores)
            #pedir la letra al usuario
            intento=input("ingrese una letra: ".strip().upper())
            intento=intento.replace("Á", "A").replace()
                        