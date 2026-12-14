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
    "PHISHING",
    "FIREWALL",
    "CIFRADO",
    "RANSOMWARE",
    "TROYANO",
    "SPYWARE",
    "ANTIVIRUS",
    "HACKER",
    "PRIVACIDAD",
    "RESPALDO",
    "AUTENTICACION",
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
total_de_puntos=0
#MENU PRINCIPAL
print("/"*60)
print(" BIENVENIDO AL JUEGO DEL AHORCADO (por mateo alvarez)")
print("/"*60)

salir= False

while not salir:
    print("========MENU PRINCIPAL=========")
    print("1. Jugar")
    print("2. ver instrucciones")
    print("3. ver puntaje")
    print("4. salir")
    opcion=input("elige una opcion dentro del rango permitido (1-4): ")
    
    if opcion == "1":
        indice=random.randint(0, len(palabras) - 1)
        palabra = palabras[indice]
        
        letras_correctas=[]
        letras_falladas=[]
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
            intento=input("ingrese una letra: ").strip().upper()
            intento=intento.replace("Á", "A").replace("É","E")
            intento=intento.replace("Í", "I").replace("Ó","O")
            intento=intento.replace("Ú", "U").replace("Ü","U")
            
            #validacion de la letra ingresada como parte de una estructura condicional 
            if len(intento) != 1:
                print (">> debes escribir una sola letra")
            elif not intento.isalpha():
                print(">> Solo se permiten letras.")
            elif intento in letras_correctas or intento in letras_falladas:
                print(">> Ya probaste la letra " + intento + ". Intenta con otra.")
            elif intento in palabra:
                letras_correctas.append(intento)
                print(">> ¡Bien! La letra", intento, "está en la palabra.")
            else:
                letras_falladas.append(intento)
                errores = errores + 1
                print(">> La letra", intento, "no está en la palabra.")
            #comprobacion de el estado de la incognita de la palabra (cuantas letras falta por adivinar)
            gano=True
            for letra in palabra:
                if letra not in letras_correctas:
                    gano=False
        #resultado de la ronda
        if gano:
                numero_de_victorias = numero_de_victorias + 1
                puntos_ronda = 10+(cantidad_de_errores_permitidos-errores)*5
                total_de_puntos = total_de_puntos +puntos_ronda
                print("\n*** ¡GANASTE! La palabra era:", palabra, "***")
                print("Ganaste", puntos_ronda, "puntos en esta ronda.")
        else:
            numero_de_derrotas=numero_de_derrotas+1
            print(dibujos[cantidad_de_errores_permitidos])
            print("\n--- PERDISTE. La palabra era:", palabra, "---")
            
        #para enseñar al usuario la definicion de las palabras
        print("¿sabias que?",palabra, "su def1inicion es: ", significados[indice])
    elif opcion == "2":
        print("\n--------------- INSTRUCCIONES ---------------")
        print("- El programa elige una palabra de ciberseguridad.")
        print("- Escribe una letra por turno para adivinarla.")
        print("- Cada letra incorrecta dibuja una parte del ahorcado.")
        print("- Tienes", cantidad_de_errores_permitidos, "errores permitidos.")
        print("- Ganas 10 puntos por palabra + 5 por cada intento sobrante.")
        print("- Al final de cada ronda aprenderás qué significa la palabra.")
    
    #puntaje acuulado en la sesion
    elif opcion == "3":
        print("\n----------------- PUNTAJE -----------------")
        print("Victorias:", numero_de_victorias)
        print("Derrotas: ", numero_de_derrotas)
        print("Puntos:   ", total_de_puntos)
    #opcion de salida
    elif opcion == "4":
        salir = True
        print("Resumen final -> Victorias: ", numero_de_victorias, "|Derrotas: ", numero_de_derrotas, "|Puntos totales", total_de_puntos)
        print("Gracias por jugar. ¡Protege siempre tus datos!")

    # Opción no válida
    else:
        print(">> Opción no válida. Escribe un número del 1 al 4.")
        