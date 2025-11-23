#Pyjokes es una biblioteca de Python que proporciona una colección de chistes cortos y divertidos

# pip install pyjokes

#idiomas en ingles 
# de german
#es español
# it italiano
#gl galiciano

# catgorias 
#neutral chistes neutrales
#twister chistes de trabalenguas
#all todos los chistes

import pyjokes

mi_chiste = pyjokes.get_joke(language="es", category="neutral")


print(mi_chiste)

