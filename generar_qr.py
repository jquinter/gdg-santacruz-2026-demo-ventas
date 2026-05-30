#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script que descarga un código QR para el repositorio de GitHub de la demo.
Utiliza la API pública de QRServer mediante la biblioteca estándar de Python (urllib).
"""

import urllib.request
import urllib.parse
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_IMAGE = os.path.join(BASE_DIR, "codigo_qr.png")
REPO_URL = "https://github.com/jquinter/gdg-santacruz-2026-demo-ventas"

def descargar_qr():
    print(f"¡Generando código QR para el repositorio: {REPO_URL}, pariente!")
    
    # Codificar la URL del repositorio
    url_codificada = urllib.parse.quote(REPO_URL)
    api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data={url_codificada}&color=10b981&bgcolor=0b0f19"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    
    try:
        req = urllib.request.Request(api_url, headers=headers)
        with urllib.request.urlopen(req) as response:
            with open(OUTPUT_IMAGE, 'wb') as out_file:
                out_file.write(response.read())
        print(f"¡Qué churo! Se ha descargado el código QR y guardado en '{OUTPUT_IMAGE}'.")
    except Exception as e:
        print(f"¡Opa! Hubo un error al descargar el código QR: {e}")

if __name__ == "__main__":
    descargar_qr()
