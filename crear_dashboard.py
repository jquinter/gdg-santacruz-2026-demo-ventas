#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script que genera el Dashboard HTML Autocontenido.
Lee 'reporte_datos.json' y genera un archivo HTML moderno, interactivo y con todo el humor cruceño.
"""

import json
import os
import base64

# Rutas de archivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_INPUT = os.path.join(BASE_DIR, "reporte_datos.json")
HTML_OUTPUT = os.path.join(BASE_DIR, "dashboard.html")

def cargar_datos():
    if not os.path.exists(JSON_INPUT):
        raise FileNotFoundError(f"No se encuentra el archivo {JSON_INPUT}. ¿Corriste limpiar.py primero?")
    with open(JSON_INPUT, 'r', encoding='utf-8') as f:
        return json.load(f)

def generar_html(data):
    # Intentar leer el código QR para embeberlo en base64
    qr_base64 = ""
    qr_path = os.path.join(BASE_DIR, "codigo_qr.png")
    if os.path.exists(qr_path):
        with open(qr_path, "rb") as qr_file:
            qr_base64 = base64.b64encode(qr_file.read()).decode("utf-8")

    # Formatear números en Python para los KPI iniciales
    total_ventas = f"{data['resumen']['total_ventas']:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    total_transacciones = data['resumen']['total_transacciones']
    total_items = data['resumen']['total_items_vendidos']
    ticket_promedio = f"{data['resumen']['ticket_promedio']:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    fecha_analisis = data['resumen']['fecha_analisis']

    # Convertir todos los datos en JSON string para inyectar en JS
    data_json_str = json.dumps(data, ensure_ascii=False)

    html_content = f"""<!DOCTYPE html>
<html lang="es" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EL TAPEQUE DE VENTAS - Dashboard Cruceño 🌴💻</title>
    
    <!-- Fuentes de Google -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Script de ApexCharts para gráficos espectaculares -->
    <script src="https://cdn.jsdelivr.net/npm/apexcharts"></script>
    
    <!-- Iconos Lucide para darle toque premium -->
    <script src="https://unpkg.com/lucide@latest"></script>

    <style>
        :root {{
            --bg-primary: #0b0f19;
            --bg-secondary: #131b2e;
            --bg-tertiary: #1e293b;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --camba-green: #10b981;
            --camba-green-glow: rgba(16, 185, 129, 0.15);
            --camba-green-border: rgba(16, 185, 129, 0.3);
            --camba-accent: #06b6d4;
            --border-color: rgba(255, 255, 255, 0.08);
            --card-gradient: linear-gradient(135deg, #131b2e 0%, #17223b 100%);
            --header-gradient: linear-gradient(90deg, #10b981 0%, #06b6d4 100%);
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Plus Jakarta Sans', 'Outfit', sans-serif;
            scrollbar-width: thin;
            scrollbar-color: var(--camba-green) var(--bg-primary);
        }}

        /* Scrollbar styling */
        *::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}
        *::-webkit-scrollbar-track {{
            background: var(--bg-primary);
        }}
        *::-webkit-scrollbar-thumb {{
            background-color: var(--camba-green);
            border-radius: 4px;
            border: 2px solid var(--bg-primary);
        }}

        body {{
            background-color: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            overflow-x: hidden;
        }}

        /* Header Estilo Premium */
        header {{
            background: rgba(19, 27, 46, 0.8);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid var(--border-color);
            padding: 1.25rem 2rem;
            position: sticky;
            top: 0;
            z-index: 50;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo-section {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }}

        .logo-icon {{
            background: var(--header-gradient);
            width: 42px;
            height: 42px;
            border-radius: 12px;
            display: flex;
            justify-content: center;
            align-items: center;
            color: #000;
            font-weight: 800;
            box-shadow: 0 0 15px var(--camba-green-glow);
        }}

        .logo-title h1 {{
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: -0.025em;
            background: var(--header-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-family: 'Outfit', sans-serif;
        }}

        .logo-title p {{
            font-size: 0.75rem;
            color: var(--text-secondary);
            font-weight: 500;
        }}

        .header-meta {{
            text-align: right;
            font-size: 0.8rem;
            color: var(--text-secondary);
        }}

        .badge-live {{
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            background: rgba(16, 185, 129, 0.1);
            color: var(--camba-green);
            padding: 0.25rem 0.65rem;
            border-radius: 9999px;
            font-weight: 600;
            font-size: 0.75rem;
            border: 1px solid var(--camba-green-border);
            margin-right: 1rem;
        }}

        .pulse-dot {{
            width: 6px;
            height: 6px;
            background-color: var(--camba-green);
            border-radius: 50%;
            display: inline-block;
            animation: pulse 1.5s infinite;
        }}

        @keyframes pulse {{
            0% {{ transform: scale(0.9); opacity: 0.5; }}
            50% {{ transform: scale(1.3); opacity: 1; }}
            100% {{ transform: scale(0.9); opacity: 0.5; }}
        }}

        /* Contenedor Principal */
        main {{
            max-width: 1400px;
            width: 100%;
            margin: 0 auto;
            padding: 2rem;
            display: flex;
            flex-direction: column;
            gap: 2rem;
            flex-grow: 1;
        }}

        /* Grid de KPIs */
        .kpis-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 1.5rem;
        }}

        .kpi-card {{
            background: var(--card-gradient);
            border: 1px solid var(--border-color);
            border-radius: 18px;
            padding: 1.5rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }}

        .kpi-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: var(--camba-green);
            opacity: 0;
            transition: opacity 0.3s ease;
        }}

        .kpi-card:hover {{
            transform: translateY(-4px);
            border-color: var(--camba-green-border);
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3), 0 0 15px var(--camba-green-glow);
        }}

        .kpi-card:hover::before {{
            opacity: 1;
        }}

        .kpi-info {{
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }}

        .kpi-label {{
            font-size: 0.85rem;
            color: var(--text-secondary);
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        .kpi-value {{
            font-size: 1.85rem;
            font-weight: 800;
            color: var(--text-primary);
            font-family: 'Outfit', sans-serif;
            letter-spacing: -0.02em;
        }}

        .kpi-subtext {{
            font-size: 0.75rem;
            color: var(--camba-green);
            font-weight: 600;
            margin-top: 0.2rem;
            display: flex;
            align-items: center;
            gap: 0.25rem;
        }}

        .kpi-icon-container {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-color);
            width: 52px;
            height: 52px;
            border-radius: 14px;
            display: flex;
            justify-content: center;
            align-items: center;
            color: var(--camba-green);
            transition: all 0.3s ease;
        }}

        .kpi-card:hover .kpi-icon-container {{
            background: var(--camba-green-glow);
            color: var(--camba-green);
            border-color: var(--camba-green-border);
            transform: rotate(6deg) scale(1.05);
        }}

        /* Grid de Visualizaciones y Gráficos */
        .charts-row-1 {{
            display: grid;
            grid-template-columns: 1.8fr 1.2fr;
            gap: 1.5rem;
        }}

        .charts-row-2 {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 1.5rem;
        }}

        @media (max-width: 1024px) {{
            .charts-row-1 {{
                grid-template-columns: 1fr;
            }}
        }}

        .chart-card {{
            background: var(--card-gradient);
            border: 1px solid var(--border-color);
            border-radius: 18px;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
            transition: border-color 0.3s ease;
        }}

        .chart-card:hover {{
            border-color: rgba(255, 255, 255, 0.15);
        }}

        .chart-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 0.75rem;
        }}

        .chart-title {{
            font-size: 1.05rem;
            font-weight: 700;
            color: var(--text-primary);
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-family: 'Outfit', sans-serif;
        }}

        .chart-title i {{
            color: var(--camba-green);
        }}

        .chart-body {{
            min-height: 320px;
            position: relative;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}

        /* Estilos del Camba Insights AI Box */
        .camba-insights-card {{
            background: linear-gradient(135deg, #10b981 0%, #047857 100%);
            border: none;
            border-radius: 18px;
            padding: 1.75rem;
            color: #0b0f19;
            position: relative;
            overflow: hidden;
            box-shadow: 0 10px 30px -10px rgba(16, 185, 129, 0.4);
        }}

        .camba-insights-card::after {{
            content: '🌴';
            position: absolute;
            right: -20px;
            bottom: -20px;
            font-size: 8rem;
            opacity: 0.12;
            transform: rotate(-15deg);
        }}

        .insights-header {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            border-bottom: 1px solid rgba(11, 15, 25, 0.15);
            padding-bottom: 0.75rem;
            margin-bottom: 1.25rem;
        }}

        .insights-title {{
            font-size: 1.2rem;
            font-weight: 800;
            font-family: 'Outfit', sans-serif;
            text-transform: uppercase;
            letter-spacing: 0.02em;
        }}

        .insights-grid {{
            display: flex;
            flex-direction: column;
            gap: 1rem;
            position: relative;
            z-index: 10;
        }}

        .insight-item {{
            background: rgba(255, 255, 255, 0.9);
            border-radius: 12px;
            padding: 1rem;
            border-left: 5px solid #0b0f19;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            transition: transform 0.2s ease;
        }}

        .insight-item:hover {{
            transform: scale(1.02);
        }}

        .insight-tag {{
            font-size: 0.7rem;
            font-weight: 800;
            text-transform: uppercase;
            color: #10b981;
            margin-bottom: 0.25rem;
            letter-spacing: 0.05em;
            display: inline-block;
            background: rgba(16, 185, 129, 0.1);
            padding: 0.1rem 0.4rem;
            border-radius: 4px;
        }}

        .insight-text {{
            font-size: 0.88rem;
            font-weight: 600;
            color: #1e293b;
            line-height: 1.4;
        }}

        /* Tabla de Datos Limpios */
        .table-section {{
            background: var(--card-gradient);
            border: 1px solid var(--border-color);
            border-radius: 18px;
            padding: 1.75rem;
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
        }}

        .table-controls {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1rem;
        }}

        .search-container {{
            position: relative;
            flex-grow: 1;
            max-width: 400px;
            min-width: 250px;
        }}

        .search-input {{
            width: 100%;
            background: var(--bg-primary);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            padding: 0.65rem 1rem 0.65rem 2.5rem;
            border-radius: 10px;
            font-size: 0.85rem;
            transition: all 0.3s ease;
        }}

        .search-input:focus {{
            outline: none;
            border-color: var(--camba-green);
            box-shadow: 0 0 10px var(--camba-green-glow);
        }}

        .search-icon {{
            position: absolute;
            left: 0.85rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
            width: 16px;
            height: 16px;
        }}

        .filters-container {{
            display: flex;
            gap: 0.75rem;
            align-items: center;
            flex-wrap: wrap;
        }}

        .select-filter {{
            background: var(--bg-primary);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            padding: 0.65rem 1.5rem 0.65rem 0.75rem;
            border-radius: 10px;
            font-size: 0.85rem;
            outline: none;
            cursor: pointer;
            transition: all 0.3s ease;
        }}

        .select-filter:focus {{
            border-color: var(--camba-green);
        }}

        /* Wrapper para hacer la tabla responsiva */
        .table-responsive {{
            width: 100%;
            overflow-x: auto;
            border-radius: 10px;
            border: 1px solid var(--border-color);
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            font-size: 0.85rem;
        }}

        thead {{
            background: rgba(255, 255, 255, 0.02);
            border-bottom: 2px solid var(--border-color);
        }}

        th {{
            padding: 0.95rem 1.25rem;
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.75rem;
            letter-spacing: 0.05em;
            color: var(--text-secondary);
        }}

        tbody tr {{
            border-bottom: 1px solid var(--border-color);
            transition: background-color 0.2s ease;
        }}

        tbody tr:hover {{
            background-color: rgba(255, 255, 255, 0.02);
        }}

        td {{
            padding: 0.85rem 1.25rem;
            color: var(--text-primary);
            font-weight: 500;
        }}

        .td-id {{
            font-family: monospace;
            font-weight: 700;
            color: var(--camba-accent);
        }}

        .badge-sucursal {{
            display: inline-block;
            padding: 0.25rem 0.5rem;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 700;
        }}

        /* Colores sutiles para sucursales */
        .badge-sc {{ background: rgba(16, 185, 129, 0.12); color: var(--camba-green); }}
        .badge-lp {{ background: rgba(59, 130, 246, 0.12); color: #3b82f6; }}
        .badge-ea {{ background: rgba(168, 85, 247, 0.12); color: #a855f7; }}
        .badge-cb {{ background: rgba(234, 179, 8, 0.12); color: #eab308; }}
        .badge-su {{ background: rgba(239, 68, 68, 0.12); color: #ef4444; }}
        .badge-tarija {{ background: rgba(249, 115, 22, 0.12); color: #f97316; }}
        .badge-oruro {{ background: rgba(20, 184, 166, 0.12); color: #14b8a6; }}
        .badge-potosi {{ background: rgba(236, 72, 153, 0.12); color: #ec4899; }}

        .badge-pago {{
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
            font-size: 0.75rem;
            font-weight: 600;
        }}

        /* Paginación */
        .pagination-container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1rem;
            margin-top: 0.5rem;
        }}

        .pagination-info {{
            font-size: 0.8rem;
            color: var(--text-secondary);
        }}

        .pagination-buttons {{
            display: flex;
            gap: 0.5rem;
        }}

        .btn-pagination {{
            background: var(--bg-primary);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            padding: 0.45rem 0.85rem;
            border-radius: 8px;
            font-size: 0.8rem;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            gap: 0.25rem;
        }}

        .btn-pagination:hover:not(:disabled) {{
            border-color: var(--camba-green);
            background: var(--camba-green-glow);
            color: var(--camba-green);
        }}

        .btn-pagination:disabled {{
            opacity: 0.4;
            cursor: not-allowed;
        }}

        /* Footer */
        footer {{
            background: var(--bg-secondary);
            border-top: 1px solid var(--border-color);
            padding: 1.5rem 2rem;
            text-align: center;
            font-size: 0.8rem;
            color: var(--text-secondary);
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            margin-top: auto;
        }}

        .footer-logo {{
            font-weight: 700;
            color: var(--text-primary);
            font-family: 'Outfit', sans-serif;
        }}

        .footer-logo span {{
            color: var(--camba-green);
        }}
    </style>
</head>
<body>

    <!-- Cabecera de la Aplicación -->
    <header>
        <div class="logo-section">
            <div class="logo-icon">
                <i data-lucide="zap" style="width: 22px; height: 22px;"></i>
            </div>
            <div class="logo-title">
                <h1>EL TAPEQUE DE VENTAS</h1>
                <p>GDG Santa Cruz 2026 • Inteligencia de Datos al Vivo</p>
            </div>
        </div>
        <div style="display: flex; align-items: center; gap: 1.5rem;">
            <!-- QR Embebido en Base64 -->
            <div id="qr-container" style="display: flex; align-items: center; gap: 0.75rem; background: rgba(255,255,255,0.02); border: 1px solid var(--border-color); padding: 0.35rem 0.75rem; border-radius: 12px;">
                <img src="data:image/png;base64,{qr_base64}" alt="Código QR" style="width: 48px; height: 48px; border-radius: 4px; border: 1px solid var(--camba-green-border);" />
                <div style="text-align: left;">
                    <p style="font-size: 0.7rem; font-weight: 700; color: var(--camba-green); display: flex; align-items: center; gap: 0.25rem; margin-bottom: 0.1rem;">
                        <i data-lucide="github" style="width: 12px; height: 12px;"></i>
                        ¡REPOSITORIO!
                    </p>
                    <p style="font-size: 0.62rem; color: var(--text-secondary); max-width: 110px; line-height: 1.2;">Escanea para descargar el código al tiro</p>
                </div>
            </div>
            <div style="text-align: right; display: flex; flex-direction: column; gap: 0.25rem;">
                <div>
                    <span class="badge-live" style="margin-right: 0;">
                        <span class="pulse-dot"></span>
                        LIVE DEMO SANTA CRUZ
                    </span>
                </div>
                <span class="header-meta">
                    <i data-lucide="calendar" style="width: 12px; height: 12px; display: inline-block; vertical-align: middle; margin-right: 3px;"></i>
                    Último análisis: {fecha_analisis}
                </span>
            </div>
        </div>
    </header>

    <!-- Contenido Principal -->
    <main>
        
        <!-- KPI Cards -->
        <div class="kpis-grid">
            
            <!-- Ventas Totales -->
            <div class="kpi-card">
                <div class="kpi-info">
                    <span class="kpi-label">Ventas Totales</span>
                    <span class="kpi-value">Bs {total_ventas}</span>
                    <span class="kpi-subtext">
                        <i data-lucide="trending-up" style="width: 14px; height: 14px;"></i>
                        Mercado Nacional Limpio
                    </span>
                </div>
                <div class="kpi-icon-container">
                    <i data-lucide="dollar-sign" style="width: 26px; height: 26px;"></i>
                </div>
            </div>

            <!-- Transacciones -->
            <div class="kpi-card">
                <div class="kpi-info">
                    <span class="kpi-label">Transacciones</span>
                    <span class="kpi-value">{total_transacciones}</span>
                    <span class="kpi-subtext" style="color: #ef4444;">
                        <i data-lucide="shield-check" style="width: 14px; height: 14px;"></i>
                        8 duplicados purgados
                    </span>
                </div>
                <div class="kpi-icon-container" style="color: var(--camba-accent);">
                    <i data-lucide="shopping-bag" style="width: 26px; height: 26px;"></i>
                </div>
            </div>

            <!-- Items Vendidos -->
            <div class="kpi-card">
                <div class="kpi-info">
                    <span class="kpi-label">Ítems Vendidos</span>
                    <span class="kpi-value">{total_items}</span>
                    <span class="kpi-subtext" style="color: #a855f7;">
                        <i data-lucide="package" style="width: 14px; height: 14px;"></i>
                        Hardware y Accesorios
                    </span>
                </div>
                <div class="kpi-icon-container" style="color: #a855f7;">
                    <i data-lucide="box" style="width: 26px; height: 26px;"></i>
                </div>
            </div>

            <!-- Ticket Promedio -->
            <div class="kpi-card">
                <div class="kpi-info">
                    <span class="kpi-label">Ticket Promedio</span>
                    <span class="kpi-value">Bs {ticket_promedio}</span>
                    <span class="kpi-subtext" style="color: #eab308;">
                        <i data-lucide="percent" style="width: 14px; height: 14px;"></i>
                        Valor por Compra
                    </span>
                </div>
                <div class="kpi-icon-container" style="color: #eab308;">
                    <i data-lucide="bar-chart-3" style="width: 26px; height: 26px;"></i>
                </div>
            </div>

        </div>

        <!-- Fila de Gráficos 1: Evolución Diaria y Sucursales -->
        <div class="charts-row-1">
            
            <!-- Gráfico de Evolución -->
            <div class="chart-card">
                <div class="chart-header">
                    <div class="chart-title">
                        <i data-lucide="activity"></i>
                        Evolución Temporal de Ventas
                    </div>
                    <span style="font-size: 0.75rem; color: var(--text-secondary);">Monto acumulado diario (Bs)</span>
                </div>
                <div class="chart-body" id="chart-evolucion">
                    <!-- Cargado por JS -->
                </div>
            </div>

            <!-- Gráfico de Sucursales -->
            <div class="chart-card">
                <div class="chart-header">
                    <div class="chart-title">
                        <i data-lucide="map-pin"></i>
                        Ventas por Sucursal
                    </div>
                    <span style="font-size: 0.75rem; color: var(--text-secondary);">Monto total acumulado (Bs)</span>
                </div>
                <div class="chart-body" id="chart-sucursales">
                    <!-- Cargado por JS -->
                </div>
            </div>

        </div>

        <!-- Camba Insights AI Box -->
        <div class="camba-insights-card">
            <div class="insights-header">
                <i data-lucide="message-square-code" style="color: #0b0f19; width: 24px; height: 24px;"></i>
                <div class="insights-title">EL CONSEJO DEL TÍO CAMA - Inteligencia Cruceña de Datos</div>
            </div>
            <div class="insights-grid">
                
                <div class="insight-item">
                    <span class="insight-tag">🔥 El Motor Cruceño</span>
                    <p class="insight-text">
                        ¡Mirá vos, pariente! La sucursal de <strong>Santa Cruz</strong> es la reina indiscutible del movimiento comercial: registramos la mayor cantidad de transacciones (<strong>122</strong>) y la mayor cantidad de productos vendidos (<strong>192</strong>). Aquí la gente no anda con chiquilladas paceñas ni abrigándose a mediodía, ¡se compra al tiro para seguir produciendo, puej!
                    </p>
                </div>

                <div class="insight-item">
                    <span class="insight-tag">🏔️ El Alto de Altura</span>
                    <p class="insight-text">
                        ¡Ay caramba! La sucursal de <strong>El Alto</strong> lidera en ingresos totales con <strong>Bs 1.199.256,57</strong> y un ticket promedio loquísimo de <strong>Bs 14.108,90</strong>. Segurísimo que a 4,000 metros de altura la gente compra laptops de alta gama para calentarse las manos con los procesadores, ¡o andan minando criptomonedas a todo dar para combatir el frío paceño!
                    </p>
                </div>

                <div class="insight-item">
                    <span class="insight-tag">🥶 La Paz y su Clima</span>
                    <p class="insight-text">
                        En <strong>La Paz</strong> se quedaron un poco rezagados en tercer puesto con <strong>Bs 240.616,27</strong> en 97 transacciones. Parece que a los paceños les cuesta un poco más sacar las manos del bolsillo para escanear el QR bajo esas temperaturas bajo cero. ¡Necesitan un buen vaso de somó cruceño para calentarse la sangre comercial!
                    </p>
                </div>

                <div class="insight-item">
                    <span class="insight-tag">🍫 Sucre y los Chocolates</span>
                    <p class="insight-text">
                        La hermosa y culta capital de <strong>Sucre</strong> aportó apenas <strong>Bs 94.296,06</strong>. Bellísima su arquitectura blanca, ideal para comer chocolates en la plaza y pasear tranquilito, pero a la hora de meterle fuerza al hardware de verdad, ¡les falta el turbo y el dinamismo de la llanura cruceña, pariente!
                    </p>
                </div>

                <div class="insight-item">
                    <span class="insight-tag">📱 La Fiebre del QR</span>
                    <p class="insight-text">
                        ¡Qué locura total! El método de pago preferido a nivel nacional es el <strong>QR</strong> con más de <strong>Bs 1.564.480,09</strong>. Con este calor de 38 grados a la sombra, ¿quién quiere andar cargando fajos de billetes sudados en el bolsillo? ¡Un escaneo rápido y a disfrutar de un heladito!
                    </p>
                </div>

            </div>
        </div>

        <!-- Fila de Gráficos 2: Categorías, Métodos de Pago y Top Productos -->
        <div class="charts-row-2">
            
            <!-- Categorías -->
            <div class="chart-card">
                <div class="chart-header">
                    <div class="chart-title">
                        <i data-lucide="layers"></i>
                        Ventas por Categoría
                    </div>
                </div>
                <div class="chart-body" id="chart-categorias">
                    <!-- Cargado por JS -->
                </div>
            </div>

            <!-- Métodos de Pago -->
            <div class="chart-card">
                <div class="chart-header">
                    <div class="chart-title">
                        <i data-lucide="credit-card"></i>
                        Métodos de Pago
                    </div>
                </div>
                <div class="chart-body" id="chart-pagos">
                    <!-- Cargado por JS -->
                </div>
            </div>

            <!-- Top Productos -->
            <div class="chart-card">
                <div class="chart-header">
                    <div class="chart-title">
                        <i data-lucide="star"></i>
                        Top 5 Productos más Vendidos
                    </div>
                </div>
                <div class="chart-body" id="chart-productos">
                    <!-- Cargado por JS -->
                </div>
            </div>

        </div>

        <!-- Tabla Interactiva de Transacciones -->
        <div class="table-section">
            <div class="chart-header" style="border: none; padding-bottom: 0;">
                <div class="chart-title">
                    <i data-lucide="table"></i>
                    Dataset Limpio e Interactivo
                </div>
                <span style="font-size: 0.75rem; color: var(--text-secondary);">Totalmente purgado de duplicados, errores de cálculo y textos inconsistentes</span>
            </div>

            <!-- Filtros e Inputs -->
            <div class="table-controls">
                
                <div class="search-container">
                    <i data-lucide="search" class="search-icon"></i>
                    <input type="text" id="table-search" class="search-input" placeholder="Buscar por producto, ID, transacción...">
                </div>

                <div class="filters-container">
                    
                    <!-- Filtro Sucursal -->
                    <select id="filter-sucursal" class="select-filter">
                        <option value="">Todas las Sucursales</option>
                        <option value="Santa Cruz">Santa Cruz</option>
                        <option value="La Paz">La Paz</option>
                        <option value="El Alto">El Alto</option>
                        <option value="Cochabamba">Cochabamba</option>
                        <option value="Sucre">Sucre</option>
                        <option value="Tarija">Tarija</option>
                        <option value="Oruro">Oruro</option>
                        <option value="Potosí">Potosí</option>
                    </select>

                    <!-- Filtro Categoría -->
                    <select id="filter-categoria" class="select-filter">
                        <option value="">Todas las Categorías</option>
                        <option value="Computación">Computación</option>
                        <option value="Celulares">Celulares</option>
                        <option value="Accesorios">Accesorios</option>
                        <option value="Wearables">Wearables</option>
                        <option value="Audio">Audio</option>
                        <option value="Otros">Otros</option>
                    </select>

                </div>

            </div>

            <!-- Tabla -->
            <div class="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>ID Transacción</th>
                            <th>Fecha</th>
                            <th>Sucursal</th>
                            <th>Categoría</th>
                            <th>Producto</th>
                            <th>Cant.</th>
                            <th>Precio Unit. (Bs)</th>
                            <th>Total (Bs)</th>
                            <th>Método Pago</th>
                        </tr>
                    </thead>
                    <tbody id="table-body">
                        <!-- Filas inyectadas por JS -->
                    </tbody>
                </table>
            </div>

            <!-- Controles Paginación -->
            <div class="pagination-container">
                <div class="pagination-info" id="pagination-info">
                    Mostrando del 1 al 10 de 500 registros
                </div>
                <div class="pagination-buttons">
                    <button class="btn-pagination" id="btn-prev" disabled>
                        <i data-lucide="chevron-left" style="width: 14px; height: 14px;"></i>
                        Anterior
                    </button>
                    <button class="btn-pagination" id="btn-next">
                        Siguiente
                        <i data-lucide="chevron-right" style="width: 14px; height: 14px;"></i>
                    </button>
                </div>
            </div>

        </div>

    </main>

    <!-- Footer -->
    <footer>
        <div class="footer-logo">EL TAPEQUE DE VENTAS <span>🌴⚡</span></div>
        <p>© 2026 - Generado de manera limpia e inteligente para GDG Santa Cruz. ¡Fuerza cruceña, pariente!</p>
        <p style="font-size: 0.7rem; opacity: 0.6; margin-top: 0.25rem;">Desarrollado con amor con Antigravity & Gemini</p>
    </footer>

    <!-- Bloque de Script con la Data inyectada -->
    <script>
        // Inicializar iconos de Lucide
        lucide.createIcons();

        // Datos limpios inyectados directamente por Python (100% autocontenido)
        const REPORTE_DATA = {data_json_str};

        console.log("¡Tapeque de datos cargado perfectamente, pariente!", REPORTE_DATA);

        // --- RENDERIZACIÓN DE GRÁFICOS CON APEXCHARTS ---
        
        // 1. Gráfico de Evolución Temporal
        const evoFechas = REPORTE_DATA.evolucion_diaria.map(d => d.fecha);
        const evoMontos = REPORTE_DATA.evolucion_diaria.map(d => d.total);

        const optionsEvolucion = {{
            chart: {{
                type: 'area',
                height: 320,
                background: 'transparent',
                foreColor: '#94a3b8',
                toolbar: {{ show: false }}
            }},
            colors: ['#10b981'],
            stroke: {{
                curve: 'smooth',
                width: 3
            }},
            fill: {{
                type: 'gradient',
                gradient: {{
                    shadeIntensity: 1,
                    opacityFrom: 0.45,
                    opacityTo: 0.05,
                    stops: [0, 100]
                }}
            }},
            dataLabels: {{ enabled: false }},
            grid: {{
                borderColor: 'rgba(255,255,255,0.05)',
                strokeDashArray: 4
            }},
            series: [{{
                name: 'Ventas Totales',
                data: evoMontos
            }}],
            xaxis: {{
                categories: evoFechas,
                type: 'datetime',
                axisBorder: {{ show: false }},
                axisTicks: {{ show: false }}
            }},
            yaxis: {{
                labels: {{
                    formatter: function (value) {{
                        return "Bs " + value.toLocaleString("es-BO", {{ minimumFractionDigits: 0, maximumFractionDigits: 0 }});
                    }}
                }}
            }},
            tooltip: {{
                theme: 'dark',
                y: {{
                    formatter: function(val) {{
                        return "Bs " + val.toLocaleString("es-BO", {{ minimumFractionDigits: 2 }});
                    }}
                }}
            }}
        }};
        const chartEvo = new ApexCharts(document.querySelector("#chart-evolucion"), optionsEvolucion);
        chartEvo.render();

        // 2. Gráfico de Ventas por Sucursal
        const sucNombres = REPORTE_DATA.sucursales.map(s => s.sucursal);
        const sucTotales = REPORTE_DATA.sucursales.map(s => s.total);

        const optionsSucursales = {{
            chart: {{
                type: 'bar',
                height: 320,
                background: 'transparent',
                foreColor: '#94a3b8',
                toolbar: {{ show: false }}
            }},
            plotOptions: {{
                bar: {{
                    borderRadius: 6,
                    horizontal: true,
                    barHeight: '65%',
                    distributed: true
                }}
            }},
            colors: ['#a855f7', '#10b981', '#3b82f6', '#eab308', '#ef4444', '#f97316', '#14b8a6', '#ec4899'],
            dataLabels: {{ enabled: false }},
            grid: {{
                borderColor: 'rgba(255,255,255,0.05)',
                strokeDashArray: 4
            }},
            series: [{{
                name: 'Ingresos Totales',
                data: sucTotales
            }}],
            xaxis: {{
                categories: sucNombres,
                axisBorder: {{ show: false }},
                labels: {{
                    formatter: function (value) {{
                        return "Bs " + value.toLocaleString("es-BO", {{ minimumFractionDigits: 0, maximumFractionDigits: 0 }});
                    }}
                }}
            }},
            yaxis: {{
                labels: {{
                    style: {{
                        fontWeight: 600
                    }}
                }}
            }},
            legend: {{ show: false }},
            tooltip: {{
                theme: 'dark',
                y: {{
                    formatter: function(val) {{
                        return "Bs " + val.toLocaleString("es-BO", {{ minimumFractionDigits: 2 }});
                    }}
                }}
            }}
        }};
        const chartSuc = new ApexCharts(document.querySelector("#chart-sucursales"), optionsSucursales);
        chartSuc.render();

        // 3. Gráfico de Categorías (Donut)
        const catNombres = REPORTE_DATA.categorias.map(c => c.categoria);
        const catTotales = REPORTE_DATA.categorias.map(c => c.total);

        const optionsCategorias = {{
            chart: {{
                type: 'donut',
                height: 320,
                background: 'transparent',
                foreColor: '#94a3b8'
            }},
            labels: catNombres,
            series: catTotales,
            colors: ['#10b981', '#06b6d4', '#a855f7', '#f97316', '#eab308', '#ef4444'],
            stroke: {{ colors: ['#131b2e'], width: 3 }},
            legend: {{
                position: 'bottom',
                horizontalAlign: 'center',
                labels: {{ colors: '#94a3b8' }}
            }},
            dataLabels: {{ enabled: false }},
            tooltip: {{
                theme: 'dark',
                y: {{
                    formatter: function(val) {{
                        return "Bs " + val.toLocaleString("es-BO", {{ minimumFractionDigits: 2 }});
                    }}
                }}
            }}
        }};
        const chartCat = new ApexCharts(document.querySelector("#chart-categorias"), optionsCategorias);
        chartCat.render();

        // 4. Métodos de Pago (Donut)
        const pagoNombres = REPORTE_DATA.metodos_pago.map(m => m.metodo);
        const pagoTotales = REPORTE_DATA.metodos_pago.map(m => m.total);

        const optionsPagos = {{
            chart: {{
                type: 'donut',
                height: 320,
                background: 'transparent',
                foreColor: '#94a3b8'
            }},
            labels: pagoNombres,
            series: pagoTotales,
            colors: ['#06b6d4', '#10b981', '#3b82f6', '#f97316'],
            stroke: {{ colors: ['#131b2e'], width: 3 }},
            legend: {{
                position: 'bottom',
                horizontalAlign: 'center',
                labels: {{ colors: '#94a3b8' }}
            }},
            dataLabels: {{ enabled: false }},
            tooltip: {{
                theme: 'dark',
                y: {{
                    formatter: function(val) {{
                        return "Bs " + val.toLocaleString("es-BO", {{ minimumFractionDigits: 2 }});
                    }}
                }}
            }}
        }};
        const chartPagos = new ApexCharts(document.querySelector("#chart-pagos"), optionsPagos);
        chartPagos.render();

        // 5. Top Productos (Ingresos) - Tomamos los 5 mejores para no saturar
        const top5Prod = REPORTE_DATA.top_productos_ingresos.slice(0, 5);
        const prodNombres = top5Prod.map(p => p.producto);
        const prodTotales = top5Prod.map(p => p.total);

        const optionsProductos = {{
            chart: {{
                type: 'bar',
                height: 320,
                background: 'transparent',
                foreColor: '#94a3b8',
                toolbar: {{ show: false }}
            }},
            plotOptions: {{
                bar: {{
                    columnWidth: '50%',
                    borderRadius: 4,
                    distributed: true
                }}
            }},
            colors: ['#10b981', '#06b6d4', '#a855f7', '#f97316', '#eab308'],
            dataLabels: {{ enabled: false }},
            grid: {{
                borderColor: 'rgba(255,255,255,0.05)',
                strokeDashArray: 4
            }},
            series: [{{
                name: 'Ingresos por Producto',
                data: prodTotales
            }}],
            xaxis: {{
                categories: prodNombres,
                labels: {{
                    rotate: -20,
                    rotateAlways: false,
                    style: {{ fontSize: '10px' }}
                }},
                axisBorder: {{ show: false }}
            }},
            yaxis: {{
                labels: {{
                    formatter: function (value) {{
                        return "Bs " + value.toLocaleString("es-BO", {{ minimumFractionDigits: 0, maximumFractionDigits: 0 }});
                    }}
                }}
            }},
            legend: {{ show: false }},
            tooltip: {{
                theme: 'dark',
                y: {{
                    formatter: function(val) {{
                        return "Bs " + val.toLocaleString("es-BO", {{ minimumFractionDigits: 2 }});
                    }}
                }}
            }}
        }};
        const chartProd = new ApexCharts(document.querySelector("#chart-productos"), optionsProductos);
        chartProd.render();


        // --- TABLA INTERACTIVA DE DATOS ---
        const dataset = REPORTE_DATA.dataset_limpio;
        let filteredData = [...dataset];
        
        let currentPage = 1;
        const rowsPerPage = 10;

        const tableBody = document.querySelector("#table-body");
        const tableSearch = document.querySelector("#table-search");
        const filterSucursal = document.querySelector("#filter-sucursal");
        const filterCategoria = document.querySelector("#filter-categoria");
        
        const btnPrev = document.querySelector("#btn-prev");
        const btnNext = document.querySelector("#btn-next");
        const paginationInfo = document.querySelector("#pagination-info");

        // Helper para obtener clase CSS de la sucursal
        function getSucursalClass(suc) {{
            switch(suc) {{
                case "Santa Cruz": return "badge-sc";
                case "La Paz": return "badge-lp";
                case "El Alto": return "badge-ea";
                case "Cochabamba": return "badge-cb";
                case "Sucre": return "badge-su";
                case "Tarija": return "badge-tarija";
                case "Oruro": return "badge-oruro";
                case "Potosí": return "badge-potosi";
                default: return "";
            }}
        }}

        // Helper para íconos de métodos de pago
        function getPagoIconHTML(metodo) {{
            let icon = "credit-card";
            if (metodo === "QR") icon = "qr-code";
            if (metodo === "Efectivo") icon = "banknote";
            if (metodo === "Transferencia") icon = "arrow-right-left";
            return `<span class="badge-pago"><i data-lucide="${{icon}}" style="width: 14px; height: 14px;"></i>${{metodo}}</span>`;
        }}

        // Renderizar la tabla con paginación
        function renderTable() {{
            tableBody.innerHTML = "";
            
            const start = (currentPage - 1) * rowsPerPage;
            const end = start + rowsPerPage;
            const pageData = filteredData.slice(start, end);

            if (pageData.length === 0) {{
                tableBody.innerHTML = `<tr><td colspan="9" style="text-align: center; padding: 2rem; color: var(--text-secondary);">
                    <i data-lucide="inbox" style="width: 32px; height: 32px; margin-bottom: 0.5rem; display: block; margin: 0 auto; opacity: 0.5;"></i>
                    ¡No pillamos ningún registro con esos filtros, pariente!
                </td></tr>`;
                lucide.createIcons();
                updatePaginationControls();
                return;
            }}

            pageData.forEach(row => {{
                const tr = document.createElement("tr");
                tr.innerHTML = `
                    <td class="td-id">${{row.id_transaccion}}</td>
                    <td>${{row.fecha}}</td>
                    <td><span class="badge-sucursal ${{getSucursalClass(row.sucursal)}}">${{row.sucursal}}</span></td>
                    <td>${{row.categoria}}</td>
                    <td style="font-weight:600; color:#fff;">${{row.producto}}</td>
                    <td style="text-align: center;">${{row.cantidad}}</td>
                    <td style="text-align: right;">${{row.precio_unitario.toLocaleString("es-BO", {{minimumFractionDigits: 2}})}}</td>
                    <td style="text-align: right; font-weight:700; color: var(--camba-green);">${{row.total.toLocaleString("es-BO", {{minimumFractionDigits: 2}})}}</td>
                    <td>${{getPagoIconHTML(row.metodo_pago)}}</td>
                `;
                tableBody.appendChild(tr);
            }});

            lucide.createIcons();
            updatePaginationControls();
        }}

        function updatePaginationControls() {{
            const totalRecords = filteredData.length;
            const totalPages = Math.ceil(totalRecords / rowsPerPage);
            
            const startIdx = totalRecords === 0 ? 0 : (currentPage - 1) * rowsPerPage + 1;
            const endIdx = Math.min(currentPage * rowsPerPage, totalRecords);

            paginationInfo.innerHTML = `Mostrando del <strong>${{startIdx}}</strong> al <strong>${{endIdx}}</strong> de <strong>${{totalRecords}}</strong> registros`;

            btnPrev.disabled = (currentPage === 1);
            btnNext.disabled = (currentPage >= totalPages || totalPages === 0);
        }}

        // Filtrar y Buscar
        function filterData() {{
            const query = tableSearch.value.toLowerCase().trim();
            const sucursalVal = filterSucursal.value;
            const categoriaVal = filterCategoria.value;

            filteredData = dataset.filter(row => {{
                // Búsqueda textual
                const matchQuery = 
                    row.id_transaccion.toLowerCase().includes(query) ||
                    row.producto.toLowerCase().includes(query) ||
                    row.categoria.toLowerCase().includes(query) ||
                    row.sucursal.toLowerCase().includes(query) ||
                    row.metodo_pago.toLowerCase().includes(query);

                // Filtro Sucursal
                const matchSucursal = sucursalVal === "" || row.sucursal === sucursalVal;

                // Filtro Categoría
                const matchCategoria = categoriaVal === "" || row.categoria === categoriaVal;

                return matchQuery && matchSucursal && matchCategoria;
            }});

            currentPage = 1;
            renderTable();
        }}

        // Listeners para filtros
        tableSearch.addEventListener("input", filterData);
        filterSucursal.addEventListener("change", filterData);
        filterCategoria.addEventListener("change", filterData);

        // Listeners para paginación
        btnPrev.addEventListener("click", () => {{
            if (currentPage > 1) {{
                currentPage--;
                renderTable();
            }}
        }});

        btnNext.addEventListener("click", () => {{
            const totalPages = Math.ceil(filteredData.length / rowsPerPage);
            if (currentPage < totalPages) {{
                currentPage++;
                renderTable();
            }}
        }});

        // Renderizado Inicial
        renderTable();
    </script>
</body>
</html>
"""
    with open(HTML_OUTPUT, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"¡Bellísimo! Se ha generado '{HTML_OUTPUT}' con el dashboard autocontenido.")

if __name__ == "__main__":
    try:
        data = cargar_datos()
        generar_html(data)
    except Exception as e:
        print(f"¡Opa! Hubo un error al generar el dashboard: {e}")
