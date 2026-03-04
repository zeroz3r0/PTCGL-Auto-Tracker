import pyperclip
import gspread
import time
import re
import os
from datetime import datetime
from collections import Counter

print("Connecting to Google Sheets...")

# === CONFIGURATION ===
MI_USUARIO = "Haise3000" 
CURRENT_TOURNAMENT = "Ranked Ladder" # Cambia esto cuando juegues un torneo
# =====================

try:
    gc = gspread.service_account(filename='credenciales.json')
    hoja = gc.open("Crustle Tracking").sheet1 
    print("Successfully connected to Google Sheets!")
except Exception as e:
    print(f"Connection error: {e}")
    exit()

def identificar_mazo(texto, jugador, es_mi_mazo=False):
    patron = rf"{jugador}'s (.*?) (?:used|is now in the Active Spot)"
    pokemon_usados = re.findall(patron, texto)
    
    if not pokemon_usados:
        return "Unknown Deck"
        
    conteo = Counter(pokemon_usados)
    
    if es_mi_mazo:
        if "Crustle" in conteo or "Dwebble" in conteo:
            return "Crustle Only"
        else:
            return " / ".join([p[0] for p in conteo.most_common(1)])
            
    else:
        diccionario_meta = {
            "Dragapult ex": "Dragapult ex", "Gardevoir ex": "Gardevoir ex",
            "Gholdengo ex": "Gholdengo ex", "Charizard ex": "Charizard ex",
            "Raging Bolt ex": "Raging Bolt ex", "Zoroark ex": "Zoroark ex",
            "Alakazam ex": "Alakazam ex", "Ogerpon Wellspring Mask ex": "Tera Box",
            "Ceruledge ex": "Ceruledge ex", "Joltik": "Joltik Box",
            "Pikachu ex": "Joltik Box", "Froslass": "Froslass Munkidori",
            "Greninja ex": "Greninja ex", "Miraidon ex": "Miraidon ex",
            "Dipplin": "Festival Lead", "Thwackey": "Festival Lead",
            "Iron Thorns ex": "Iron Thorns ex", "Garchomp ex": "Garchomp ex",
            "Pidgeot ex": "Pidgeot Control", "Snorlax": "Snorlax Stall",
            "Roaring Moon ex": "Roaring Moon ex", "Gouging Fire ex": "Gouging Fire ex",
            "Lugia VSTAR": "Lugia VSTAR", "Regidrago VSTAR": "Regidrago VSTAR"
        }
        
        for pokemon in conteo.keys():
            if pokemon in diccionario_meta:
                return diccionario_meta[pokemon]
                
        soportes_comunes = [
            "Fezandipiti ex", "Squawkabilly ex", "Lumineon V", "Rotom V", "Radiant Greninja", 
            "Mew ex", "Bidoof", "Bibarel", "Cleffa", "Manaphy", "Jirachi", "Munkidori",
            "Dreepy", "Drakloak", "Duskull", "Dusclops", "Dusknoir", "Charmander", "Charmeleon", 
            "Ralts", "Kirlia", "Pidgey", "Pidgeotto", "Gimmighoul", "Beldum", "Metang", "Comfey", 
            "Bulbasaur", "Ivysaur", "Chikorita", "Bayleef", "Meganium", "Budew", "Zarude", 
            "Ogerpon Teal Mask ex", "Noctowl", "Fan Rotom", "Bouffalant"
        ]
        
        pokemon_limpios = [p for p in conteo.keys() if p not in soportes_comunes]
        if not pokemon_limpios:
            pokemon_limpios = list(conteo.keys()) 
            
        top_pokemon = [p for p, c in Counter({k: v for k, v in conteo.items() if k in pokemon_limpios}).most_common(2)]
        top_pokemon.sort() 
        return " / ".join(top_pokemon)

def extraer_datos_log(texto):
    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    
    jugadores_encontrados = re.findall(r"^(.+?) drew 7 cards", texto, re.MULTILINE)
    jugadores = list(set([j.strip() for j in jugadores_encontrados]))
    
    oponente = "Unknown"
    if len(jugadores) >= 2:
        oponente = jugadores[1] if jugadores[0] == MI_USUARIO else jugadores[0]

    resultado = "Unknown"
    ganador_match = re.search(r"([A-Za-z0-9_-]+) wins\.", texto)
    if ganador_match:
        ganador = ganador_match.group(1).strip()
        if ganador == MI_USUARIO:
            resultado = "Win"
        else:
            resultado = "Loss"

    mi_mazo = identificar_mazo(texto, MI_USUARIO, es_mi_mazo=True)
    mazo_rival = identificar_mazo(texto, oponente, es_mi_mazo=False)

    return [fecha_actual, CURRENT_TOURNAMENT, mi_mazo, mazo_rival, resultado], oponente, resultado


print(f"Listening to clipboard for user: {MI_USUARIO}...")
print("(Press Ctrl+C to exit)")

ultima_entrada = ""

while True:
    try:
        contenido = pyperclip.paste()
        
        if "drew 7 cards" in contenido and "wins." in contenido and contenido != ultima_entrada:
            print("\nMatch finished detected! Processing...")
            
            # Extraemos los datos
            datos, nombre_oponente, win_loss = extraer_datos_log(contenido)
            
            # 1. Subir a Google Sheets
            hoja.append_row(datos, table_range="A1")
            
            # 2. Guardar el Replay en una carpeta local
            if not os.path.exists("Replays"):
                os.makedirs("Replays")
                
            hora_archivo = datetime.now().strftime("%H%M%S")
            nombre_archivo = f"Replays/{datos[0]}_{hora_archivo}_vs_{nombre_oponente}_{win_loss}.txt"
            
            with open(nombre_archivo, "w", encoding="utf-8") as f:
                f.write(contenido)
            
            print(f"-> Success! Logged to Sheets: {datos}")
            print(f"-> Replay saved to: {nombre_archivo}")
            ultima_entrada = contenido
            
    except Exception as e:
        pass
        
    time.sleep(2)
