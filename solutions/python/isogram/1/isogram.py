def is_isogram(phrase):
    ''' la funcion recorre una palabra e idenfica si tiene letras repetidas y se detiene en esta dando como resultado un True o un False para los casos de que este repetida False si no True '''
    letra_vista = set()
     
    for letra in phrase.lower() :
        if letra.isalpha() and  letra in letra_vista:
            return False
        letra_vista.add(letra)   
    return True
        
        
