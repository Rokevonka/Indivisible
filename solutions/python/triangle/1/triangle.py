def equilateral(sides):
    a=sides[0]
    b=sides[1]
    c=sides[2]
    equil=False
    if all(side>0 for side in sides)and(a + b >= c and b + c>=a and a + c >= b):
        if a==b==c:   
            equil=True
    return equil
        
       
   


def isosceles(sides):
    a=sides[0]
    b=sides[1]
    c=sides[2]
    equil=False
    if all(side>0 for side in sides)and(a + b >= c and b + c>=a and a + c >= b):
        if (a==b)or(b==c)or(a==c):   
           equil=True
        
    return equil



def scalene(sides):
    a=sides[0]
    b=sides[1]
    c=sides[2]
    equil=False
    if all(side>0 for side in sides)and(a + b >= c and b + c>=a and a + c >= b):
        if (a!=b)and (a!=c)and (b!=c):   
           equil=True
        
    return equil
