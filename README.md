# Buscador de Patrones Gramaticales (Text UAO)

Este script (`UAO.py`) es una herramienta sencilla para el análisis lingüístico de textos. Permite buscar ocurrencias de construcciones gramaticales específicas dentro de archivos de texto (`.txt`) o carpetas completas.

## 🔍 Funcionalidad

El script analiza archivos de texto palabra por palabra para encontrar patrones sintácticos.

- Patrón actual: Busca la construcción `"lo que [palabra] pasa"` (ej. "lo que realmente pasa", "lo que le pasa").
- Modos de uso:
  1.  Archivo individual: Analiza un archivo específico indicado por el usuario.
  2.  Carpeta completa: Analiza todos los archivos `.txt` dentro de una carpeta seleccionada.

## 📂 Estructura

- `UAO.py`: Script principal en Python.
- `textos/`: Carpeta que contiene textos de ejemplo (ej. `Loreto_Abat_Oliba.txt`) para realizar pruebas.

## 🚀 Uso

Ejecuta el script desde la terminal:

```bash
python UAO.py
```

Sigue las instrucciones en pantalla:
1.  Introduce `1` para un archivo específico o presiona `Enter` para escanear una carpeta.
2.  Introduce el nombre del archivo o carpeta cuando se solicite.

## 🛠️ Personalización

Para buscar otros patrones, puedes modificar la función `busquedas` y `sintaxis1` dentro de `UAO.py`.
