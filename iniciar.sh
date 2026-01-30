#!/bin/bash

echo "🚀 Iniciando proceso para Terraria 1.4.5.2..."

# 1. Iniciar el demonio de Tailscale en segundo plano
echo "🔑 Levantando Tailscale..."
sudo tailscaled > /dev/null 2>&1 &
sleep 2

# 2. Conectar a la red (si no está conectado, te dará el link)
sudo tailscale up

# 3. Mostrar la IP para que sepas a cuál conectarte
echo "✅ Tu IP de Tailscale es:"
tailscale ip -4

# 4. Entrar a la carpeta del servidor y arrancar
# Ajusta la ruta si tu carpeta se llama distinto
cd /workspaces/server/1452/Linux/

echo "🎮 Arrancando Servidor de Terraria..."
./TerrariaServer.bin.x86_64 -port 7777
