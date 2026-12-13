def is_armstrong_number(number):
      number= str(number)
      resultado = 0                
      for i in number:
       amstrong=int(i)
       resultado += amstrong ** len(number)
      return resultado == int(number)

print(is_armstrong_number(9))
         
         
