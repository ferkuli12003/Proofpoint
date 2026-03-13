# leo el archivo de texto y lo guardo en una variable
with open('archivo.txt', 'r', encoding='utf-8') as archivo:
    contenido = archivo.read()

# paso las palabras a minusculas y reemplazo signos por espacios vacios
contenido = contenido.lower() 
contenido = contenido.replace('.', '').replace(',', '').replace('!', '').replace('?', '').replace(';', '').replace(':', '') 

# de igual manera que en el ejercicio anterior, defino un diccionario clave-valor con las distintas tildes del alfabeto y su valor en vocal sin tilde, reemplazando estas en las palabtas
#uso items() para poder obtener las tuplas de las vocales con y sin tilde, que luego en el for usaré con replace()
tildes = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'}
for con_tilde, sin_tilde in tildes.items():
    contenido = contenido.replace(con_tilde, sin_tilde)

# convierto de texto a lista
palabras = contenido.split()

# defino un diccionario vacio que almacenará las palabras encontradas en el texto y su frecuencia
frecuencias = {}

# recorre el texto, si encuentra la palabra en el diccionario de frecuencias, incrementa el contador. en caso de que no, asigna el valor 1 a esa clave
for palabra in palabras:
    if palabra in frecuencias:
        frecuencias[palabra] += 1  
    else:
        frecuencias[palabra] = 1   



# quiero saber la cantidad de palabras en el diccionario, para ver si aplica el top 10 de palabras más frecuentes
total_palabras = len(frecuencias)

# indico si será posible hacer el top 10, o hay menos palabras en el diccionario
if total_palabras < 10:
    print(f"El texto solo tiene {total_palabras} palabras distintas.")
    vueltas = total_palabras  
else:
    vueltas = 10              #

print("--- PALABRAS MÁS FRECUENTES ---")

# estructura de for anidados. 
for i in range(vueltas):
    
    palabra_ganadora = ""
    maxima_cantidad = 0
    
    for palabra in frecuencias:
        cantidad = frecuencias[palabra]
        
        if cantidad > maxima_cantidad:
            maxima_cantidad = cantidad
            palabra_ganadora = palabra
            
    # hago esto porque al probar el código a veces volvía a considerar la misma palabra ganadora, así que modifico su frecuencia para que no sea considera nuevamente
    print(f"{i + 1}. '{palabra_ganadora}': {maxima_cantidad}")
    frecuencias[palabra_ganadora] = 0
