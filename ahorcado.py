#JUEGI DEL AHORCADO 
#UNIVERSIDAD INTERNACIONAL DEL ECUADOR 
#INGENIERIA EN CIBERSEGURIDAD
#MATEO ALVAREZ
#LOGICA DE PROGRAMACION
#TRABAJO AUTONOMO 2
#IMPORTACION DE RANDOM
import random
#DATOS INIICALES
palabras = ["ciberseguridad", "logica", "monica", "firewall", "repetitivo", "condicional", "variable", "estructura", "ganador", "programacion", "intento"]
#PREPARACION DEL JUEGO
palabra_secreta = random.choice(palabras)
palabra_escondida = ["_"]*len(palabra_secreta)
intentos = 6
letras_usadas = []
#OUTPUT DEL MENSAJE DE BIENVENIDA AL JUEGO
print("/"*60)
print("            BIENVENIDO AL JUEGO DEL AHORCADO")
print("/"*60)
print("la palabra tiene", len(palabra_secreta), "letras")
#CICLO REPETITIVO PRINCIPAL
while intentos > 0 and "_" in palabra_escondida:
    print("palabra:",",".join(palabra_escondida))
    print("intentos restantes", intentos)
    print("letras usadas",",".join(letras_usadas))
    #INPUT
    letra = input ("ingresa una letra: ").lower().strip()
    #ESTRUCTURAS CONDICIONALES/VALIDACION DE LA LETRA INGRESADA
    if len(letra) !=1:
        print("solo debes ingresar solo una letra")    
        continue
    elif not letra.isalpha():
        print("letra invalida, intentelo de nuevo")
        continue
    elif letra in letras_usadas:
        print ("ya usasre la letra"+ letra+"intenta con otra ")
        continue
    #SI PASA LA VALIDACION LA LETRA SE GUARDA COMO USADA
    letras_usadas.append(letra)
    #LA LETRA ESTA EN LA PALABRA 
    if letra in palabra_secreta:
        print("¡Bien! La letra '" + letra + "' esta en la palabra.")

        # [8] CICLO REPETITIVO (for): recorre cada posicion
        # y descubre la letra donde aparezca
        for i in range(len(palabra_secreta)):
            if palabra_secreta[i] == letra:
                palabra_escondida[i] = letra
    else:
        intentos = intentos - 1      # se resta una vida
        print("La letra '" + letra + "' NO esta en la palabra.")
        