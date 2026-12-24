def is_pangram(sentence):
    words=sentence.lower()
    englis="abcdefghijklmnopqrstuvwxyz"
    pangrama=[]
    for char in words:
        if char.isalpha() and char not in pangrama:
            pangrama.append(char)
    return len(pangrama) == 26
    
