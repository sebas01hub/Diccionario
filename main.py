word = input("Escribe una palabra que no entiendas (¡con mayúsculas!), luego de escribirla te dara el significado de la palabra: ")
meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROFL": "una respuesta a una broma",
            "SHEESH": "ligera desaprobación",
            "CREEPY": "aterrador, siniestro",
            "AGGRO": "ponerse agresivo/enojado",
            }
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Esta palabra no se encuentra en el diccionario")
