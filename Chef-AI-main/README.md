# Chef AI 🍳

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)

Chef AI es una aplicación web inteligente construida con Streamlit que transforma una foto de tus ingredientes en recetas deliciosas y creativas. Utiliza el poder de la IA multimodal de Google Gemini para analizar las imágenes y generar recetas completas y estructuradas, incluyendo una funcionalidad innovadora de **lectura en voz alta integrada**.

## ✨ Características Principales

- **🔍 Análisis de Ingredientes por Imagen:** Sube una foto y la IA identificará automáticamente los ingredientes disponibles.
- **🤖 Generación de Recetas Inteligentes:** Obtén recetas detalladas con tiempos de preparación, porciones, instrucciones paso a paso, consejos profesionales y beneficios nutricionales.
- **🎵 Lectura en Voz Alta Integrada:** Escucha la receta completa con un solo clic - sin reproductores externos ni ventanas adicionales.
- **🎨 Interfaz Intuitiva:** Diseño limpio y moderno centrado en la experiencia del usuario.
- **📸 Búsqueda de Imágenes de Platos:** Visualiza el resultado final con una imagen representativa de la receta generada.
- **⚡ Procesamiento Rápido:** Generación instantánea de recetas usando IA avanzada.

## 🎵 Cómo Usar la Lectura en Voz Alta

1. **Sube una imagen** de tus ingredientes disponibles
2. **Selecciona el tipo de comida** (desayuno, almuerzo, cena, etc.)
3. **Genera la receta** haciendo clic en "Generar Receta"
4. **Escucha la receta completa** haciendo clic en "🔊 Leer en Voz Alta"
5. **Disfruta** mientras la aplicación lee automáticamente toda la receta en español

La funcionalidad de audio incluye:
- Lectura completa del título y descripción
- Enumeración detallada de ingredientes
- Instrucciones paso a paso
- Consejos profesionales
- Beneficios nutricionales

## 🛠️ Tecnologías Utilizadas

- **Streamlit** - Framework web para aplicaciones de datos
- **Google Gemini AI** - IA multimodal para análisis de imágenes y generación de texto
- **gTTS (Google Text-to-Speech)** - Conversión de texto a voz en español
- **PIL (Pillow)** - Procesamiento de imágenes
- **Python** - Lenguaje de programación principal

## Cómo Ejecutar el Proyecto Localmente

Sigue estos pasos para poner en marcha la aplicación en tu propio entorno.

### 1. Prerrequisitos

- Python 3.8 o superior
- `pip` y `venv` instalados

### 2. Clonar el Repositorio

```bash
git clone https://github.com/ronriale/ceff_IA.git
cd ceff_IA
```

### 3. Configurar el Entorno Virtual

Es una buena práctica usar un entorno virtual para aislar las dependencias del proyecto.

```bash
# Crear el entorno virtual
python3 -m venv .venv

# Activar el entorno (en Linux/macOS)
source .venv/bin/activate

# En Windows, usa:
# .venv\Scripts\activate
```

### 4. Instalar las Dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar las Claves de API

Crea un archivo llamado `.env` en la raíz del proyecto y añade tus claves de API de Google Gemini y Tavily.

```
GOOGLE_API_KEY="TU_API_KEY_DE_GOOGLE_AQUI"
TAVILY_API_KEY="TU_API_KEY_DE_TAVILY_AQUI"
```

### 6. Ejecutar la Aplicación

Una vez que todo esté configurado, lanza la aplicación con Streamlit.

```bash
streamlit run app.py
```

¡La aplicación debería abrirse automáticamente en tu navegador!

## 🚀 Despliegue

### Streamlit Community Cloud
Este proyecto está listo para ser desplegado en [Streamlit Community Cloud](https://share.streamlit.io/). Simplemente:

1. Conecta tu repositorio de GitHub
2. Añade las claves de API como "Secrets":
   - `GOOGLE_API_KEY`
   - `TAVILY_API_KEY`
3. Haz clic en "Deploy"

### Despliegue Local
La aplicación ya está configurada para ejecutarse localmente siguiendo los pasos de instalación anteriores.

## 📋 Requisitos del Sistema

- **Python:** 3.8 o superior
- **RAM:** Mínimo 2GB
- **Espacio en disco:** 500MB libres
- **Conexión a internet:** Requerida para APIs de IA

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 📞 Contacto

**Ronald Rondon** - rondonricaurte@gmail.com

Enlace del proyecto: [https://github.com/ronriale/ceff_IA](https://github.com/ronriale/ceff_IA)

## 🙏 Agradecimientos

- Google Gemini por la API de IA multimodal
- Streamlit por el framework web increíble
- Comunidad de Python por las librerías de código abierto