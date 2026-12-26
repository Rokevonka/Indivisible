def is_valid(isbn):
    isbn=isbn.lower()
    isbnsin_guiones= isbn.replace("-","")
    multiplicador=10
    conversion_numerales={"0":0,"1":1, "2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"x":10}
    if len(isbnsin_guiones) != 10 :
        return False
    suma=0
    for caracters in isbnsin_guiones:
        if caracters not in conversion_numerales :
            return False
        elif caracters=="x" and multiplicador!=1:
            return False
        valor=conversion_numerales[caracters]
        suma+=multiplicador*valor
        multiplicador-=1
        
    return suma%11 == 0
       
        
        