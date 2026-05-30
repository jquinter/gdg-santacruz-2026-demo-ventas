#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de limpieza y análisis de datos de ventas - GDG Santa Cruz 2026.
¡Limpiando este tapeque de datos más rápido que tomarse un somó helado, pariente!
"""

import csv
import re
import json
import os
from datetime import datetime

# Rutas de archivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "ventas_sucias.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "ventas_limpias.csv")
JSON_OUTPUT = os.path.join(BASE_DIR, "reporte_datos.json")

def limpiar_numero(val_str):
    """
    Limpia cadenas numéricas cochinas y las convierte a float.
    Maneja formatos como: 'Bs 5.619,72', '-418.10', '16.784,26', 'Bs2.542,25'
    """
    if not val_str:
        return None
    
    # Trim y quitar signos extraños como Bs, Bs., $, etc.
    s = val_str.strip()
    s = re.sub(r'[bB][sS]\.?\s*', '', s) # Quitar Bs, Bs., bs, etc.
    s = s.replace(' ', '')
    
    if not s:
        return None
        
    # Verificar si es negativo (guardar signo por si acaso, aunque luego usemos abs)
    es_negativo = s.startswith('-')
    if es_negativo:
        s = s[1:]
        
    # Analizar separadores
    # Formato latino clásico: 16.784,26 (miles con punto, decimal con coma)
    # O a veces solo coma decimal: 293,33
    if ',' in s and '.' in s:
        # Si la coma está después del punto, es formato latino (1.234,56)
        if s.find('.') < s.find(','):
            s = s.replace('.', '').replace(',', '.')
        else:
            # Formato anglosajón (1,234.56)
            s = s.replace(',', '')
    elif ',' in s:
        # Solo hay coma. Si es un separador de decimal (ej. 293,33)
        # Asumimos que es decimal si está cerca del final (a 1 o 2 posiciones del final)
        # O si es el único separador no-numérico
        s = s.replace(',', '.')
        
    try:
        val = float(s)
        return -val if es_negativo else val
    except ValueError:
        return None

def estandarizar_fecha(fecha_str):
    """
    Estandariza fechas a formato YYYY-MM-DD.
    Maneja: YYYY-MM-DD, YYYY/MM/DD, DD-MM-YYYY, DD/MM/YYYY
    """
    if not fecha_str:
        return None
    
    s = fecha_str.strip()
    # Reemplazar barras por guiones para simplificar
    s = s.replace('/', '-')
    
    # Intentar parsear YYYY-MM-DD
    try:
        dt = datetime.strptime(s, "%Y-%m-%d")
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        pass
        
    # Intentar parsear DD-MM-YYYY
    try:
        dt = datetime.strptime(s, "%d-%m-%Y")
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        pass
        
    # Expresión regular para capturar DD-MM-YYYY si lo anterior falla
    match = re.match(r'^(\d{1,2})-(\d{1,2})-(\d{4})$', s)
    if match:
        d, m, y = match.groups()
        return f"{y}-{m.zfill(2)}-{d.zfill(2)}"
        
    return s # Retorna el original si no se puede estandarizar, para posterior depuración

def estandarizar_sucursal(sucursal_str):
    """
    Estandariza las sucursales del país a nombres correctos.
    ¡Con cariño cruceño!
    """
    if not sucursal_str:
        return "Desconocido"
        
    s = sucursal_str.strip().lower()
    
    # Mapeo
    if "santa cruz" in s or "sta. cruz" in s or "sta cruz" in s:
        return "Santa Cruz"
    elif "la paz" in s:
        return "La Paz"
    elif "el alto" in s:
        return "El Alto"
    elif "cochabamba" in s or "cbba" in s:
        return "Cochabamba"
    elif "tarija" in s:
        return "Tarija"
    elif "sucre" in s:
        return "Sucre"
    elif "oruro" in s:
        return "Oruro"
    elif "potosi" in s or "potosí" in s:
        return "Potosí"
    else:
        return sucursal_str.strip().title()

def estandarizar_metodo_pago(pago_str):
    """
    Estandariza los métodos de pago.
    """
    if not pago_str:
        return "Otros"
        
    s = pago_str.strip().lower()
    if "qr" in s:
        return "QR"
    elif "tarjeta" in s:
        return "Tarjeta"
    elif "transferencia" in s:
        return "Transferencia"
    elif "efectivo" in s:
        return "Efectivo"
    else:
        return pago_str.strip().title()

def estandarizar_categoria_producto(cat_str, prod_str):
    """
    Estandariza categorías y nombres de productos.
    """
    c = cat_str.strip().title() if cat_str else "Otros"
    p = prod_str.strip() if prod_str else "Desconocido"
    
    # Estandarizar tilde en computación
    if "Computacion" in c:
        c = "Computación"
        
    # Estandarizar productos específicos
    p_lower = p.lower()
    if "laptop pro 15" in p_lower:
        p = "Laptop Pro 15"
    elif "laptop air 13" in p_lower:
        p = "Laptop Air 13"
    elif "powerbank" in p_lower:
        p = "Powerbank 20000mAh"
    elif "teclado mecanico" in p_lower or "teclado mecánic" in p_lower:
        p = "Teclado Mecánico"
    elif "cargador usb-c" in p_lower:
        p = "Cargador USB-C"
    elif "funda protectora" in p_lower:
        p = "Funda Protectora"
    elif "webcam hd" in p_lower:
        p = "Webcam HD"
    elif "parlante bluetooth" in p_lower:
        p = "Parlante Bluetooth"
    elif "smartphone galaxy s" in p_lower:
        p = "Smartphone Galaxy S"
    elif "smartphone galaxy a" in p_lower:
        p = "Smartphone Galaxy A"
    elif "smartphone xiaomi" in p_lower:
        p = "Smartphone Xiaomi Redmi"
    elif "smartwatch" in p_lower:
        p = "Smartwatch"
    elif "mouse gamer" in p_lower:
        p = "Mouse Gamer"
    elif "audifonos inalambricos" in p_lower or "audífonos" in p_lower:
        p = "Audífonos Inalámbricos"
    elif "tablet 10" in p_lower:
        p = "Tablet 10"
    else:
        p = p.title()
        
    return c, p

def procesar_limpieza():
    print("¡Empezando la limpieza del tapeque de datos, pariente!")
    
    transacciones_vistas = set()
    datos_limpios = []
    
    with open(INPUT_FILE, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for idx, fila in enumerate(reader, 1):
            id_txn = fila.get("id_transaccion", "").strip()
            
            # 1. Control de duplicados idénticos o por ID de transacción
            if id_txn in transacciones_vistas:
                # Comprobamos si es duplicado exacto. Si el ID ya existe, lo saltamos para asegurar unicidad
                # (en datasets sucios, transacciones repetidas suelen ser duplicados de carga)
                print(f" -> Saltando fila duplicada {idx}: ID {id_txn}")
                continue
            
            if id_txn:
                transacciones_vistas.add(id_txn)
            else:
                id_txn = f"TXN-ERR-{idx:05d}"
            
            # 2. Estandarizar sucursal y fecha
            sucursal = estandarizar_sucursal(fila.get("sucursal", ""))
            fecha = estandarizar_fecha(fila.get("fecha", ""))
            
            # 3. Estandarizar categoría y producto
            categoria, producto = estandarizar_categoria_producto(
                fila.get("categoria", ""), 
                fila.get("producto", "")
            )
            
            # 4. Estandarizar método de pago
            metodo_pago = estandarizar_metodo_pago(fila.get("metodo_pago", ""))
            
            # 5. Estandarizar cantidad
            try:
                cantidad = int(fila.get("cantidad", "1").strip())
                if cantidad <= 0:
                    cantidad = 1
            except ValueError:
                cantidad = 1
                
            # 6. Estandarizar precios y totales
            precio_unitario = limpiar_numero(fila.get("precio_unitario", ""))
            total = limpiar_numero(fila.get("total", ""))
            
            # Corregir valores negativos
            if precio_unitario is not None:
                precio_unitario = abs(precio_unitario)
            if total is not None:
                total = abs(total)
                
            # Lógica para rellenar vacíos o corregir inconsistencias (como el total de 999999)
            # Primero, si tenemos ambos y son inconsistentes (permitiendo un margen de error pequeño)
            if precio_unitario is not None and total is not None:
                calculado = cantidad * precio_unitario
                # Si el total es un outlier descarado o difiere mucho del cálculo real:
                if total > 50000 or abs(total - calculado) > 1.0:
                    # Corregimos el total basado en precio y cantidad
                    total = calculado
            elif precio_unitario is not None and total is None:
                total = cantidad * precio_unitario
            elif precio_unitario is None and total is not None:
                precio_unitario = total / cantidad
            else:
                # Si ambos son nulos, ponemos valores por defecto basados en el producto (caso extremo)
                # Para evitar esto, asignamos un precio estándar temporal de 100.00
                precio_unitario = 100.00
                total = cantidad * precio_unitario
                
            # Redondear a 2 decimales
            precio_unitario = round(precio_unitario, 2)
            total = round(total, 2)
            
            datos_limpios.append({
                "id_transaccion": id_txn,
                "fecha": fecha,
                "sucursal": sucursal,
                "categoria": categoria,
                "producto": producto,
                "cantidad": cantidad,
                "precio_unitario": precio_unitario,
                "total": total,
                "metodo_pago": metodo_pago
            })
            
    # Guardar en CSV limpio
    columnas = ["id_transaccion", "fecha", "sucursal", "categoria", "producto", "cantidad", "precio_unitario", "total", "metodo_pago"]
    with open(OUTPUT_FILE, mode='w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columnas)
        writer.writeheader()
        writer.writerows(datos_limpios)
        
    print(f"¡Listo, pariente! Guardamos {len(datos_limpios)} filas bien limpiecitas en '{OUTPUT_FILE}'.")
    return datos_limpios

def generar_estadisticas(datos):
    """
    Genera métricas clave para el reporte visual y las guarda en formato JSON.
    """
    total_ventas_bolivia = sum(d["total"] for d in datos)
    total_transacciones = len(datos)
    total_items_vendidos = sum(d["cantidad"] for d in datos)
    ticket_promedio = total_ventas_bolivia / total_transacciones if total_transacciones > 0 else 0
    
    # Agrupaciones
    sucursales = {}
    categorias = {}
    metodos_pago = {}
    productos = {}
    ventas_diarias = {}
    
    for d in datos:
        suc = d["sucursal"]
        cat = d["categoria"]
        met = d["metodo_pago"]
        prod = d["producto"]
        fecha = d["fecha"]
        total = d["total"]
        cant = d["cantidad"]
        
        # Sucursales
        if suc not in sucursales:
            sucursales[suc] = {"total": 0.0, "cantidad": 0, "transacciones": 0}
        sucursales[suc]["total"] += total
        sucursales[suc]["cantidad"] += cant
        sucursales[suc]["transacciones"] += 1
        
        # Categorías
        if cat not in categorias:
            categorias[cat] = 0.0
        categorias[cat] += total
        
        # Métodos de Pago
        if met not in metodos_pago:
            metodos_pago[met] = {"total": 0.0, "transacciones": 0}
        metodos_pago[met]["total"] += total
        metodos_pago[met]["transacciones"] += 1
        
        # Productos
        if prod not in productos:
            productos[prod] = {"total": 0.0, "cantidad": 0, "categoria": cat}
        productos[prod]["total"] += total
        productos[prod]["cantidad"] += cant
        
        # Ventas Diarias
        if fecha not in ventas_diarias:
            ventas_diarias[fecha] = 0.0
        ventas_diarias[fecha] += total
        
    # Redondear y ordenar agrupaciones
    # Sucursales ordenadas por total de ventas de mayor a menor
    sucursales_list = []
    for k, v in sucursales.items():
        sucursales_list.append({
            "sucursal": k,
            "total": round(v["total"], 2),
            "cantidad": v["cantidad"],
            "transacciones": v["transacciones"],
            "ticket_promedio": round(v["total"] / v["transacciones"], 2) if v["transacciones"] > 0 else 0
        })
    sucursales_list.sort(key=lambda x: x["total"], reverse=True)
    
    # Categorías ordenadas por total
    categorias_list = [{"categoria": k, "total": round(v, 2)} for k, v in categorias.items()]
    categorias_list.sort(key=lambda x: x["total"], reverse=True)
    
    # Métodos de pago ordenados por transacciones
    metodos_list = [{"metodo": k, "total": round(v["total"], 2), "transacciones": v["transacciones"]} for k, v in metodos_pago.items()]
    metodos_list.sort(key=lambda x: x["total"], reverse=True)
    
    # Productos top (por ingresos)
    productos_list = []
    for k, v in productos.items():
        productos_list.append({
            "producto": k,
            "categoria": v["categoria"],
            "total": round(v["total"], 2),
            "cantidad": v["cantidad"]
        })
    # Top 10 productos más vendidos por ingresos
    top_productos_ingresos = sorted(productos_list, key=lambda x: x["total"], reverse=True)[:10]
    # Top 10 productos más vendidos por cantidad
    top_productos_cantidad = sorted(productos_list, key=lambda x: x["cantidad"], reverse=True)[:10]
    
    # Ventas diarias ordenadas por fecha
    ventas_diarias_list = [{"fecha": k, "total": round(v, 2)} for k, v in ventas_diarias.items()]
    ventas_diarias_list.sort(key=lambda x: x["fecha"])
    
    reporte = {
        "resumen": {
            "total_ventas": round(total_ventas_bolivia, 2),
            "total_transacciones": total_transacciones,
            "total_items_vendidos": total_items_vendidos,
            "ticket_promedio": round(ticket_promedio, 2),
            "fecha_analisis": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        },
        "sucursales": sucursales_list,
        "categorias": categorias_list,
        "metodos_pago": metodos_list,
        "top_productos_ingresos": top_productos_ingresos,
        "top_productos_cantidad": top_productos_cantidad,
        "evolucion_diaria": ventas_diarias_list,
        "dataset_limpio": datos # Embeber todo para la tabla interactiva
    }
    
    with open(JSON_OUTPUT, mode='w', encoding='utf-8') as f:
        json.dump(reporte, f, ensure_ascii=False, indent=2)
        
    print(f"¡Churísimo! Guardamos las estadísticas calculadas en '{JSON_OUTPUT}' para que el dashboard las lea al tiro.")
    return reporte

if __name__ == "__main__":
    datos = procesar_limpieza()
    generar_estadisticas(datos)
