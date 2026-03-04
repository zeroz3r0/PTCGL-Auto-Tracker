# 🏆 Pokémon TCG Live - Auto Match Tracker & Winrate Calculator

[🇪🇸 Leer en Español](#-instrucciones-en-español) | [🇬🇧 Read in English](#-english-instructions)

---

## 🇬🇧 English Instructions

A fully automated background tracker for Pokémon TCG Live. It reads your exported game logs from the clipboard and sends the data (Date, Your Deck, Opponent's Meta Deck, and Result) straight to a Google Sheet to automatically calculate your winrates.

### ⚠️ IMPORTANT SECURITY NOTE
**NEVER upload your `credenciales.json` file to GitHub.** This file gives access to your Google Drive. Always use a `.gitignore` file to hide it.

### Step 1: Google Cloud Setup (The API Magic)
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a **New Project** (e.g., `PTCGL-Tracker`).
3. Search for and **Enable** both the **Google Sheets API** and the **Google Drive API**.
4. Go to **APIs & Services > Credentials** and click **+ Create Credentials > Service Account**.
5. Give it a name and click Done. Copy the generated **email address** of this bot.
6. Click on the new Service Account, go to the **Keys** tab, click **Add Key > Create new key > JSON**.
7. Download the file, rename it to `credenciales.json`, and place it in the same folder as the Python script.

### Step 2: Google Sheets Setup
1. Create a new Google Sheet and name it whatever you like.
2. Click **Share** (top right) and invite the **bot's email address** you copied earlier as an **Editor**.
3. Set up your columns. The script expects the data to start at `A1` and uses 5 columns: Date, Event, My Deck, Opponent Deck, Result.
4. Set up your Winrate formulas on the right side of the sheet (use `UNIQUE`, `COUNTIF`, and `COUNTIFS` to make it automatic!).

### Step 3: Python Setup
1. Install [Python](https://www.python.org/downloads/) (Make sure to check "Add Python to PATH" during installation).
2. Open your terminal/command prompt and install the required libraries:
   `pip install pyperclip gspread`
3. Open `tracker.py` in a text editor and change the `MI_USUARIO = "YourNameHere"` variable to your exact in-game username.
4. Update the `hoja = gc.open("Your Sheet Name").sheet1` line to match the exact name of your Google Sheet.

### Step 4: How to Use
1. Run the script: `python tracker.py`.
2. Play a match in Pokémon TCG Live.
3. On the victory/defeat screen, click **Export Log**.
4. The script will automatically detect the log in your clipboard, process the decks, and send it to your Google Sheet!

---

## 🇪🇸 Instrucciones en Español

Un rastreador en segundo plano totalmente automatizado para Pokémon TCG Live. Lee los registros (logs) exportados desde el portapapeles y envía los datos (Fecha, Tu Mazo, Mazo del Rival y Resultado) directamente a un Google Sheet para calcular tus winrates automáticamente.

### ⚠️ NOTA DE SEGURIDAD IMPORTANTE
**NUNCA subas tu archivo `credenciales.json` a GitHub.** Este archivo da acceso a tu Google Drive. Usa siempre un archivo `.gitignore` para ocultarlo.

### Paso 1: Configurar Google Cloud (La magia de la API)
1. Ve a la [Consola de Google Cloud](https://console.cloud.google.com/).
2. Crea un **Nuevo Proyecto** (ej. `PTCGL-Tracker`).
3. Busca y **Habilita** (Enable) tanto la **Google Sheets API** como la **Google Drive API**.
4. Ve a **API y servicios > Credenciales** y haz clic en **+ Crear Credenciales > Cuenta de servicio**.
5. Ponle un nombre y dale a Listo. Copia el **correo electrónico** que se genera para este bot.
6. Haz clic en la Cuenta de Servicio creada, ve a la pestaña **Claves**, haz clic en **Agregar clave > Crear clave nueva > JSON**.
7. Descarga el archivo, cámbiale el nombre a `credenciales.json` y ponlo en la misma carpeta que tu script de Python.

### Paso 2: Configurar Google Sheets
1. Crea un nuevo Google Sheet.
2. Haz clic en **Compartir** (arriba a la derecha) e invita al **correo electrónico del bot** que copiaste antes con permisos de **Editor**.
3. Configura tus columnas. El script enviará los datos a partir de `A1` en este orden: Fecha, Evento, Mi Mazo, Mazo Rival, Resultado.
4. Configura tus fórmulas de Winrate a la derecha de la hoja (puedes usar `ÚNICO`, `CONTAR.SI` y `CONTAR.SI.CONJUNTO` para automatizarlo).

### Paso 3: Configurar Python
1. Instala [Python](https://www.python.org/downloads/) (Asegúrate de marcar "Añadir Python al PATH" durante la instalación).
2. Abre tu terminal o consola de comandos e instala las librerías necesarias:
   `pip install pyperclip gspread`
3. Abre `tracker.py` en un bloc de notas y cambia la variable `MI_USUARIO = "TuNombreAqui"` por tu nombre exacto dentro del juego.
4. Actualiza la línea `hoja = gc.open("Nombre De Tu Hoja").sheet1` para que coincida exactamente con el nombre de tu archivo de Google Sheets.

### Paso 4: Cómo usarlo
1. Ejecuta el script: `python tracker.py`.
2. Juega una partida en Pokémon TCG Live.
3. En la pantalla final de victoria/derrota, haz clic en **Exportar Registro** (Export Log).
4. El script detectará el texto en tu portapapeles, analizará los mazos y lo enviará todo mágicamente a tu Google Sheets.