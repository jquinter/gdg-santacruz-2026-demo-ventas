# 🌴 BITÁCORA DE LA SESIÓN AL VIVO 💻
> **GDG Santa Cruz 2026 - Crónica del Desarrollo de la Demo**

¡Qué tal pariente! En este documento te dejamos el registro paso a paso de cómo fuimos construyendo esta demo en vivo interactiva, respondiendo al tiro a cada una de tus instrucciones bajo el calor de la inteligencia artificial.

---

## ⏳ Cronología del Desarrollo (Paso a Paso)

### 🌴 Paso 1: El Desafío del Tapeque Sucio
* **Instrucción del Usuario**: `/goal Limpia, analiza y visualiza ./ventas_sucias.csv. Genera un dashboard HTML autocontenido y guarda todo aquí.`
* **Acción Realizada**: 
  * Diagnosticamos el archivo `ventas_sucias.csv` pillando problemas de fechas inconsistentes, nombres de sucursales mal configurados, monedas con el prefijo "Bs", signos negativos erróneos y un total inflado de `999999`.
  * Desarrollamos un script de limpieza en Python puro llamado `limpiar.py` que purga **8 registros duplicados exactos** (dejando **500 transacciones limpias**), estandariza campos de texto, corrige las matemáticas cruzadas e imputa datos faltantes.

### 🎨 Paso 2: La Creación del Dashboard Autocontenido
* **Acción Realizada**:
  * Diseñamos un frontend interactivo de primer nivel en Modo Oscuro (`dashboard.html`) con acentos verde esmeralda cruceño y cian digital.
  * Escribimos `crear_dashboard.py` para precalcular agregaciones (guardadas en `reporte_datos.json`) y embeberlas como un objeto JavaScript dentro del HTML. **¡Esto elimina problemas de CORS y permite usar el dashboard 100% offline!**
  * Integramos **ApexCharts** con animaciones fluidas, un panel de **AI Insights del Tío Camba** con humor local y una tabla dinámica con paginación y buscador reactivo.

### 🌐 Paso 3: Lanzamiento al Navegador
* **Instrucción del Usuario**: `Quiero revisar lo que construiste. Abrelo en el navegador`
* **Acción Realizada**: 
  * Ejecutamos el comando de sistema `open dashboard.html` para abrirlo de inmediato en tu navegador web predeterminado, permitiéndote probar los gráficos y la búsqueda reactiva de primera mano.

### 📁 Paso 4: Poniendo Orden con Git
* **Instrucción del Usuario**: `Quedó genial! quiero que conviertas toda esta carpeta en un repositorio git.`
* **Acción Realizada**:
  * Escribimos un archivo `.gitignore` para bloquear archivos basura temporales.
  * Inicializamos el repositorio local con `git init` y realizamos el commit inicial: `"Commit inicial: Limpieza de datos de ventas y dashboard interactivo GDG Santa Cruz 2026 🌴💻"`.

### ☁️ Paso 5: Volando a la Nube con GitHub CLI
* **Instrucción del Usuario**: `Usando el comando GH CLi y aprovechando que estoy logeado, quiero que crees un repositorio remoto y hagas push del contenido que has creado. Ah, y por favor, crea un README.md adecuado.`
* **Acción Realizada**:
  * Redactamos un archivo `README.md` estético e interactivo que detalla la arquitectura de la solución y las métricas comerciales logradas.
  * Ejecutamos comandos encadenados de Git y la herramienta de GitHub CLI `gh repo create` para crear de forma automatizada tu repositorio público: **[gdg-santacruz-2026-demo-ventas](https://github.com/jquinter/gdg-santacruz-2026-demo-ventas)** y hacer push directo de la rama `main`.

### 📲 Paso 6: El QR Verde Esmeralda para la Diapositiva
* **Instrucción del Usuario**: `para concluir, quiero que crees un código QR para que los asistentes puedan rápidamente copiar la URL y descargar el código que acabamos de generar.`
* **Acción Realizada**:
  * Creamos el script `generar_qr.py` que descarga un código QR personalizado (en los colores de la demo: verde esmeralda y fondo gris oscuro) apuntando a la URL del repositorio remoto.
  * **¡El Toque Maestro!** Modificamos el compilador de HTML para que lea el QR y lo inyecte en formato **Base64** directamente en la cabecera de `dashboard.html`. ¡Así, cualquier asistente de la conferencia puede escanear el QR directamente de la pantalla gigante mientras presentas!

### 📝 Paso 7: La Bitácora Final
* **Instrucción del Usuario**: `Para terminar, puedes incorporar en el repositorio un documento markdown con el paso a paso de lo que yo hice en esta sesion?`
* **Acción Realizada**:
  * Escribimos este documento (`BITACORA.md`) que sirve de registro histórico e interactivo de todo el proceso de co-programación realizado.

---
> **GDG Santa Cruz 2026** - ¡Un demo en vivo impecable, pariente! De la llanura cruceña para el mundo. 🌴⚡💻
