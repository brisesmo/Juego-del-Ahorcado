intentos = 6 
letras_adivinadas = 0 
palabra_adivinada = False 
palabra_secreta = 'python' #palabra secreta que el jugador debe adivinar. Temporalmente solo python
mostrador_de_palabra = '_'*len(palabra_secreta)#esta línea crea una cadena de guiones bajos del mismo tamaño que la palabra secreta para que el jugador pueda ver cuántas letras tiene la palabra
print (mostrador_de_palabra)
while palabra_adivinada == False and intentos > 0: #bucle que se ejecuta mientras el jugador no haya adivinado la palabra y tenga intentos restantes
    print ('Te quedan', intentos, 'intentos.')
    intento=input ('Escribe una letra o palabra: ').lower() #esta línea solicita al jugador que ingrese una letra o palabra y la convierte a minúsculas para que no haya conflicto con la palabra secreta
    if intento == palabra_secreta: #esta línea verifica si el jugador ha adivinado la palabra secreta
        palabra_adivinada = True
        print ('¡Felicidades! ¡Adivinaste la palabra!:', palabra_secreta)
    elif len(intento) == 1 and intento in palabra_secreta: #esta línea verifica si el jugador ha adivinado una letra de la palabra secreta
        print (intento,'si está en la palabra.')
        letras_adivinadas += 1 #esta línea incrementa la cantidad de letras adivinadas correctamente. Temporamente solo cuenta la cantidad de letras adivinadas, no si son correctas o no dicha funcionalidad se implementará en el futuro junto con otras estructuras de datos para almacenar las letras adivinadas y mostrarlas en el mostrador de palabra
        print (mostrador_de_palabra)
        if letras_adivinadas == len(palabra_secreta): #esta línea verifica si el jugador ha adivinado todas las letras de la palabra secreta
            palabra_adivinada = True
            print ('¡Felicidades! ¡Adivinaste la palabra!:', palabra_secreta)
    else:
        intentos -= 1 #esta línea disminuye la cantidad de intentos restantes del jugador asegurando que el juego termine cuando el jugador se quede sin intentos
        print (intento,'no está en la palabra.''Te quedan', intentos, 'intentos.')
if intentos == 0:
    print ('¡Perdiste! La palabra era:', palabra_secreta) #esta línea se ejecuta cuando el jugador se queda sin intentos y muestra la palabra secreta