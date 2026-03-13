import csv 
from datetime import datetime

def normalizar_nombre_serie(texto): 
    if texto is None:
        return ""
    else:
        #con split divido el titulo en una lista de palabras
        # con join uno esa lista con un solo espacio entre palabras
        #con lower paso todo a minusculas
        return " ".join(texto.split()).lower()


contador_episodios_entrada = 0
contador_episodios_eliminados = 0
episodios_corregidos = 0
duplicados_detectados = 0
catalogo_limpio = {}


# supongo que el archivo csv no tiene los encabezados, pero planteo otra solucion en caso de que los tenga
formato_episodios = ['Series Name', 'Season Number', 'Episode Number', 'Episode Title', 'Air Date']


with open('catalogo_sucio.csv', mode='r', encoding='utf-8') as archivo_entrada:

    episodios = csv.DictReader(archivo_entrada, fieldnames=formato_episodios)
    primera_fila = next(episodios)
    #verifico si la primera fila contiene los encabezados
    if primera_fila['Series Name'] == 'Series Name':
        pass 

    else:
        #si no están los encabezados, vuelvo a colocar el puntero al inicio del archivo
        archivo_entrada.seek(0)
        episodios = csv.DictReader(archivo_entrada, fieldnames=formato_episodios)

    for episodio in episodios: 

        contador_episodios_entrada += 1
        nombre_serie = episodio['Series Name'] 
        hubo_cambio = False


        if nombre_serie == None or nombre_serie.strip() == "":
            contador_episodios_eliminados += 1
            continue


        nombre_serie_limpio = normalizar_nombre_serie(nombre_serie)

        if nombre_serie_limpio != nombre_serie:
            hubo_cambio = True


        # limpiieza numero de temporada  
        try: 
            temporada_sucio = episodio['Season Number']
            temporada = int(float(episodio['Season Number']))
            if temporada < 0: temporada = 0
            #cambio a string para poder efectuar comparacion 
            if str(temporada) != temporada_sucio.strip():
                hubo_cambio = True

        except (ValueError, TypeError):
            temporada = 0
            hubo_cambio = True


        #limpieza numero de episodio 
        try:
            num_episodio_sucio = episodio['Episode Number']
            num_episodio = int(float(episodio['Episode Number']))
            if num_episodio < 0: num_episodio = 0
            #lo mismo que con temporada, cambio a string para comparar con el valor original
            if str(num_episodio) != num_episodio_sucio.strip():
                hubo_cambio = True

        except (ValueError, TypeError):
            num_episodio = 0  
            hubo_cambio = True


        # limpieza titulo episodio 
        try:
            tit_episodio_sucio = episodio['Episode Title']  
            if episodio['Episode Title'] == None or episodio['Episode Title'].strip() == "":
                tit_episodio = "Untitled Episode"
            else:
                    tit_episodio = episodio['Episode Title'].strip() 
            if tit_episodio != tit_episodio_sucio.strip():
                hubo_cambio = True
        except (ValueError, TypeError):
            tit_episodio = "Untitled Episode"
            hubo_cambio = True


        # parseo fecha 
        fecha = episodio['Air Date']
        try:
            fecha_parseada =datetime.strptime(fecha.strip(), '%Y-%m-%d')
            fecha_limpia = fecha_parseada.strftime('%Y-%m-%d')
            if fecha_limpia != fecha.strip():
                hubo_cambio = True
        except (ValueError, TypeError, AttributeError):
            fecha_limpia = 'Unknown'
            hubo_cambio = True



        #descarte en caso de que falte numero de episodio, titulo Y fecha del mismo
        if num_episodio == 0 and tit_episodio == "Untitled Episode" and fecha_limpia == 'Unknown':
            contador_episodios_eliminados += 1
            continue 


        if hubo_cambio:
            episodios_corregidos += 1

       #deduplicacion
       
        pk = (nombre_serie_limpio, temporada, num_episodio)
        datos = (tit_episodio, fecha_limpia)

        #no duplicado
        if pk not in catalogo_limpio:
            catalogo_limpio[pk] = datos
        # duplicado
        else:
            duplicados_detectados += 1
            #aplico prioridad de fechas
            tit_viejo, fecha_vieja = catalogo_limpio[pk]

            if fecha_limpia != 'Unknown' and fecha_vieja == 'Unknown':
                catalogo_limpio[pk] = datos

            elif tit_episodio != "Untitled Episode" and tit_viejo == "Untitled Episode":
                catalogo_limpio[pk] = datos

#archivo de salida

with open('episodes_clean.csv', mode='w', encoding= 'utf-8', newline='') as archivo_salida:
    
    escritor = csv.DictWriter(archivo_salida, fieldnames=formato_episodios)
    
    escritor.writeheader()

    for pk, datos in catalogo_limpio.items():
        escritor.writerow({
            'Series Name': pk[0],
            'Season Number': pk[1],
            'Episode Number': pk[2],
            'Episode Title': datos[0],
            'Air Date': datos[1]
        })

with open('report.md', mode='w', encoding='utf-8') as reporte:
    
    reporte.write("Data Cleaning Report\n\n")
    reporte.write(f"Input records: {contador_episodios_entrada}\n")
    reporte.write(f"Output records: {len(catalogo_limpio)}\n")
    reporte.write(f"Discarded entries: {contador_episodios_eliminados}\n")
    reporte.write(f"Corrected entries: {episodios_corregidos}\n")
    reporte.write(f"Duplicated entries: {duplicados_detectados}\n")


    reporte.write("\n\nDeduplication Strategy\n")
    reporte.write("\n\nI built a Primary Key (PK) containing the minimum necessary values to uniquely identify each episode (series name, season number, and episode number), associating it with 'secondary' values such as the air date and episode title. I defined a dictionary data structure to store the entire catalog that was corrected and normalized in the previous steps.\n " \
    "The programming logic was as follows: within the for loop, if the Primary Key (PK) was not found in the catalog, I added the record belonging to that PK to the dictionary, associating it with the data tuple. In the event a duplicate was found, I evaluated the priorities set in the prompt (records with a valid date took priority over those with 'Unknown', as did episodes with a valid title assigned). If the current iteration's record met these conditions, it replaced the existing one in the collection. If it did not, no replacements were made.")
