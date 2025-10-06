from collections import Counter
import re

def desenkriptatu(testua, mapping):
    emaitza = "" 
    for i in testua.upper():
        if i in mapping:
            emaitza += mapping[i]
        else:
            emaitza += i
    return emaitza

testu_zifratua = input("Sartu testu zifratua:")
ordezkapena = {'X': 'E', 'E': 'A', 'K': 'R', 'I': 'O', 'C': 'I', 'J': 'N', 'T': 'L', 'A': 'D', 'R': 'C', 'Z': 'U', 'H': 'T', 'N': 'S', 'P': 'M', 'D': 'P', 'Q': 'B', 'O': 'F', 'S': 'Q', 'G': 'J', 'V': 'Y', 'U': 'G', 'M': 'H', 'F': 'X', 'L': 'Z'}

print("\n")
print("Desenkriptatutako testua:")
print(desenkriptatu(testu_zifratua, ordezkapena))


#bakarrik_hitzak = re.sub(r'[^A-ZÑ]', '', testu_zifratua.upper())
#frekuentziak = Counter(testu_zifratua)
#gaztelerako_frekuentziak = list("EAOLSNDRUITCPMYQBHGFVJÑZXKW")