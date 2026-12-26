def rotate(text, key):
    cifrado=""
    for letra in text:
        if letra.islower():
            inicio=ord("a")
        elif letra.isupper():
            inicio=ord("A")
        else :
              cifrado+=letra
              continue 
        posicion=ord(letra)-inicio
        nueva_posicion=(posicion+key)%26
        nueva=chr(nueva_posicion+inicio)
        cifrado+=nueva    
    return cifrado
            

            