import os
import subprocess
import time

def ejecutar(comando, shell=True):
    try:
        return subprocess.check_output(comando, shell=shell, stderr=subprocess.STDOUT).decode()
    except subprocess.CalledProcessError as e:
        return f"Error: {e.output.decode()}"

print("🚀 --- INICIADOR DE TERRARIA 1.4.5.2 (PYTHON) ---")

# 1. Iniciar Tailscale
print("🔑 Levantando Tailscale...")
os.system("sudo tailscaled > /dev/null 2>&1 &")
time.sleep(2)
os.system("sudo tailscale up")

# 2. Mostrar IP de Tailscale
ip = ejecutar("tailscale ip -4").strip()
print(f"✅ Tu IP de Tailscale es: {ip}")

# 3. Buscar el ejecutable automáticamente
print("🔍 Buscando el servidor...")
ruta_posible = "/workspaces/server/1452/Linux/TerrariaServer.bin.x86_64"

if os.path.exists(ruta_posible):
    os.chdir(os.path.dirname(ruta_posible))
    os.system("chmod +x TerrariaServer.bin.x86_64")
    print(f"🎮 Arrancando en: {os.getcwd()}")
    # Ejecutamos el server
    os.system("./TerrariaServer.bin.x86_64 -port 7777")
else:
    print(f"❌ No encontré el server en {ruta_posible}")
    print("Tip: Revisa que hayas descomprimido el archivo .zip en la carpeta correcta.")