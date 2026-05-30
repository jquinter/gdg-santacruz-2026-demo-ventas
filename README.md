# 🌴 EL TAPEQUE DE VENTAS 💻
> **GDG Santa Cruz 2026 - Live Demo de Inteligencia de Datos**

¡Qué tal pariente! Bienvenido a este repositorio tecnológico creado especialmente para el GDG Santa Cruz 2026. Aquí vas a pillar un pipeline completo de limpieza, análisis de negocio y visualización interactiva de un conjunto de datos cochino (`ventas_sucias.csv`), convertido en un dashboard web interactivo y espectacular. 

Todo fue resuelto utilizando **Python puro** (sin dependencias externas) y una hermosa interfaz frontend autocontenida que funciona al tiro en cualquier navegador.

---

## 🧼 El Problema de los Datos Cochina
El tapeque de datos original `ventas_sucias.csv` venía con todos los "clavos" posibles que harían sufrir a un paceño abrigado con chalina a 3,600 metros:
1. **Fechas cruzadas**: Formatos mezclados de tipo `YYYY-MM-DD`, `YYYY/MM/DD` y `DD-MM-YYYY`.
2. **Nombres mal escritos**: Inconsistencias ortográficas y abreviaturas en sucursales (`Sta. Cruz`, `santa cruz`, `Cbba`, `LA PAZ`, etc.).
3. **Precios y totales con basura**: Valores con prefijos de moneda `"Bs"`, separadores de miles y decimales mal configurados (ej. `16.784,26`), valores negativos inválidos y un outlier absurdo en total de `999999`.
4. **Registros duplicados**: Transacciones idénticas cargadas doble vez.
5. **Nulos**: Campos faltantes en precio unitario o total.

---

## 🛠️ El Algoritmo Camba de Limpieza (`limpiar.py`)
Para solucionar esto de raíz, el script realiza las siguientes operaciones:
* **Purgado de Duplicados**: Se eliminan transacciones repetidas usando un set de identificadores.
* **Estandarización de Fechas**: Conversión automática a formato ISO `YYYY-MM-DD`.
* **Mapeo de Sucursales**: Unificación a nombres correctos (`Santa Cruz`, `La Paz`, `Cochabamba`, `El Alto`, `Sucre`, `Tarija`, `Oruro`, `Potosí`).
* **Saneamiento Numérico**: Remoción de prefijos, corrección de signos negativos y unificación del punto decimal.
* **Recálculo Cruzado**: Imputación de nulos y corrección de outliers basándose en la relación `total = cantidad * precio_unitario`.
* **Estandarización de Textos**: Title Case uniforme en categorías, productos y métodos de pago (`QR`, `Tarjeta`, `Efectivo`, `Transferencia`).

---

## 📈 Los Insights del Negocio
El pipeline consolida las métricas nacionales en un archivo JSON precalculado:
* **¡El Alto la rompe!** Lidera las ventas nacionales en dinero con más de **Bs 1.19 millones** y un ticket promedio loquísimo de **Bs 14,108.90**. Seguro que a 4,000 metros necesitan computadoras de alta gama para calentarse las manos con los procesadores o andar minando cripto para capear el frío.
* **Santa Cruz, la locomotora comercial.** Lidera en cantidad absoluta de clientes (**122 transacciones**) e ítems vendidos (**192 unidades**). Aquí el dinero fluye rápido bajo este sol de 38 grados. ¡El motor del país, puej!
* **Sucre y los chocolates.** Aportó apenas Bs 94,296.06. Preciosa su arquitectura blanca y sus chocolates, pero para mover millones en hardware, ¡les falta el turbo y el dinamismo de la llanura cruceña!
* **La Fiebre del QR**: Es el rey absoluto de los métodos de pago con más de **Bs 1.56 millones**. Y tiene lógica: con este calor, ¿quién quiere andar cargando billetes físicos en el bolsillo? ¡Un escaneo rápido y a disfrutar de un somó helado!

---

## 🎨 El Dashboard Interactivo (`dashboard.html`)
Un frontend premium en **Modo Oscuro** que destaca por ser **100% autocontenido y offline** (los datos limpios se inyectan como un objeto JavaScript, eliminando problemas de CORS locales al abrirlo directo en tu computadora con doble clic).

### 🌟 Características:
* **Gráficos Dinámicos (ApexCharts)**:
  * Evolución temporal de facturación diaria.
  * Ventas por Sucursal (Barras horizontales).
  * Participación por Categoría y Método de pago (Donuts).
  * Top 5 Productos más vendidos.
* **AI Insights Box (El Consejo del Tío Camba)**: Resumen humorístico interactivo del análisis.
* **Tabla Reactiva**: Buscador textual reactivo en tiempo real y dropdowns de filtrado por Sucursal y Categoría con paginación integrada de 10 registros.

---

## 🚀 Cómo Correr el Proyecto Localmente

1. **Clona este repositorio**:
   ```bash
   git clone <url-de-este-repositorio>
   cd antigravity_cli
   ```
2. **Ejecuta la Limpieza y Análisis**:
   ```bash
   python3 limpiar.py
   ```
3. **Compila/Genera el Dashboard**:
   ```bash
   python3 crear_dashboard.py
   ```
4. **¡Disfruta!**
   Simplemente haz doble clic sobre el archivo `dashboard.html` para abrirlo en tu navegador favorito. ¡Funciona totalmente offline, pariente!

---
> **GDG Santa Cruz 2026** - Live Demo con amor y código limpio. ¡Que viva la tecnología en el oriente boliviano! 🌴⚡
