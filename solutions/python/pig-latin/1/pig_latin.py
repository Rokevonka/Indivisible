def translate_word(text):
    text=text.strip()
    vocales=("a","e","i","o","u")
    excepciones=("xr","yt")

    if text.startswith(vocales + excepciones):
        return text + "ay"

    for posicion, letra in enumerate(text):
        if letra in vocales or (letra=="y" and posicion>0 ):
            if letra == "u" and text[posicion - 1] == "q":
                posicion+=1
            return text[posicion:] + text[:posicion] + "ay"
            
def translate(text):
    resultado = []
    for palabra in text.split():
        resultado.append(translate_word(palabra))
    return " ".join(resultado)
        