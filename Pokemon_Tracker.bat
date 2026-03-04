@echo off
echo Iniciando el Tracker de Crustle...

:: 1. Ve a la carpeta de tu script
cd "C:\Users\sergi\Desktop\Tracker_PTCGL"

:: 2. Inicia el script de Python en una ventana nueva
start cmd /k "python tracker.py"

:: 3. Espera 2 segunditos para asegurar que el script arranca
timeout /t 2 /nobreak > NUL

:: 4. Abre Pokémon TCG Live (Tienes que poner la ruta de tu juego aquí)
start "" "C:\Users\sergi\The Pokémon Company International\Pokémon Trading Card Game Live"

exit