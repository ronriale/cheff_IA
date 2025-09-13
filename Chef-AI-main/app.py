import streamlit as st
from PIL import Image
import utils
from gtts import gTTS
import pygame
import threading
import time
import tempfile
import os

def generate_audio_file(text, filename):
    """Genera archivo de audio usando gTTS"""
    try:
        tts = gTTS(text=text, lang='es', slow=False)
        tts.save(filename)
        return True
    except Exception as e:
        st.error(f"Error generando audio: {e}")
        return False

def play_audio(filename):
    """Reproduce audio usando pygame"""
    try:
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        return True
    except Exception as e:
        st.error(f"Error reproduciendo audio: {e}")
        return False

def pause_audio():
    """Pausa la reproducción"""
    try:
        pygame.mixer.music.pause()
    except:
        pass

def unpause_audio():
    """Reanuda la reproducción"""
    try:
        pygame.mixer.music.unpause()
    except:
        pass

def stop_audio():
    """Detiene la reproducción"""
    try:
        pygame.mixer.music.stop()
    except:
        pass

def get_audio_status():
    """Obtiene el estado actual de la reproducción"""
    try:
        return pygame.mixer.music.get_busy()
    except:
        return False

def init_pygame():
    """Inicializa pygame mixer"""
    if not pygame.mixer.get_init():
        pygame.mixer.init()

def generate_recipe_audio(recipe_data):
    """Genera audio completo de la receta"""
    text_parts = []

    # Título
    text_parts.append(f"Receta: {recipe_data['recipe_name']}.")

    # Ingredientes
    ingredients_text = "Ingredientes: "
    for ing in recipe_data["recipe_ingredients"]:
        ingredients_text += f"{ing['quantity']} {ing['name']}, "
    ingredients_text = ingredients_text.rstrip(", ") + "."
    text_parts.append(ingredients_text)

    # Instrucciones
    for i, step in enumerate(recipe_data["instructions"]):
        text_parts.append(f"Paso {i+1}: {step}.")

    # Unir todo el texto
    full_text = " ".join(text_parts)

    # Crear archivo temporal
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
        filename = temp_file.name

    if generate_audio_file(full_text, filename):
        return filename
    return None

def control_audio():
    """Función principal de control de audio"""
    init_pygame()

    # Generar audio si no existe
    if 'audio_file' not in st.session_state:
        recipe_data = st.session_state.get('recipe_data')
        if recipe_data:
            audio_file = generate_recipe_audio(recipe_data)
            if audio_file:
                st.session_state.audio_file = audio_file
                st.session_state.audio_status = 'stopped'
            else:
                st.error("Error generando audio")
                return

    audio_file = st.session_state.get('audio_file')
    if not audio_file or not os.path.exists(audio_file):
        st.error("Archivo de audio no encontrado")
        return

    # Control de reproducción
    if st.session_state.get('audio_status') == 'stopped':
        if play_audio(audio_file):
            st.session_state.audio_status = 'playing'
    elif st.session_state.get('audio_status') == 'playing':
        pause_audio()
        st.session_state.audio_status = 'paused'
    elif st.session_state.get('audio_status') == 'paused':
        unpause_audio()
        st.session_state.audio_status = 'playing'

def stop_audio_complete():
    """Detiene completamente la reproducción y limpia"""
    stop_audio()
    st.session_state.audio_status = 'stopped'

def restart_audio():
    """Reinicia la reproducción desde el principio"""
    stop_audio()
    audio_file = st.session_state.get('audio_file')
    if audio_file and os.path.exists(audio_file):
        play_audio(audio_file)
        st.session_state.audio_status = 'playing'

st.set_page_config(layout="centered")

def main():
    # --- Header Centrado ---
    with st.container():
        st.image("Chef-AI-main/logo.png", width=200) # Logo centrado y con tamaño fijo
        st.title("Chef AI 🍳")
        st.subheader("Sube una foto de tus ingredientes y descubre una receta increíble.")
    
    st.divider()

    uploaded_file = st.file_uploader(
        "Arrastra y suelta una imagen aquí o haz clic para seleccionar", 
        type=["jpg", "png", "jpeg"]
    )
    
    meal_type = st.selectbox(
        "¿Para qué comida buscas una receta?",
        ("Desayuno", "Almuerzo", "Cena", "Postre", "Snack")
    )
    
    submit_button = st.button("Generar Receta")

    if submit_button and uploaded_file is not None:
        image = Image.open(uploaded_file)

        with st.spinner("Creando una receta única para ti... 👨‍🍳"):
            try:
                # 1. Generar la receta estructurada
                recipe_data = utils.get_structured_recipe(image, meal_type)

                if recipe_data:
                    # Guardar la receta en session_state
                    st.session_state.recipe_data = recipe_data
                    # 2. Obtener una imagen para la receta
                    recipe_image_url = utils.get_recipe_image(recipe_data["recipe_name"])
                    st.session_state.recipe_image_url = recipe_image_url
                else:
                    st.error("No se pudo generar una receta. La respuesta de la IA no fue válida. Inténtalo de nuevo.")

            except Exception as e:
                st.error(f"Ocurrió un error inesperado: {e}")

    # Mostrar la receta si existe en session_state
    if 'recipe_data' in st.session_state:
        recipe_data = st.session_state.recipe_data
        recipe_image_url = st.session_state.get('recipe_image_url')

        # --- Mostrar la receta con el nuevo diseño vertical ---

        # Imagen del plato
        if recipe_image_url:
            st.image(recipe_image_url, caption=recipe_data["recipe_name"], width='stretch')

        # Título y descripción
        st.header(recipe_data["recipe_name"])
        st.write(recipe_data["description"])

        # Metadatos de la receta
        meta_cols = st.columns(5)
        with meta_cols[0]:
            st.info(f"**Prep:**\n{recipe_data['prep_time']}")
        with meta_cols[1]:
            st.info(f"**Cook:**\n{recipe_data['cook_time']}")
        with meta_cols[2]:
            st.info(f"**Servings:**\n{recipe_data['servings']}")
        with meta_cols[3]:
            st.info(f"**Category:**\n{recipe_data['category']}")
        with meta_cols[4]:
            st.success(f"**{recipe_data['difficulty']}**")

        st.divider()

        # Ingredientes
        st.subheader("🛒 Ingredientes")
        for ing in recipe_data["recipe_ingredients"]:
            st.checkbox(f"**{ing['quantity']}** {ing['name']}")

        st.divider()

        # Instrucciones
        st.subheader("👨‍🍳 Instrucciones")
        for i, step in enumerate(recipe_data["instructions"]):
            st.markdown(f"**Paso {i+1}:** {step}")

        st.divider()

        # Consejos y Beneficios
        if recipe_data.get("pro_tips"):
            st.subheader("💡 Pro Tips")
            for tip in recipe_data["pro_tips"]:
                st.markdown(f"• {tip}")

        if recipe_data.get("nutritional_benefits"):
            st.subheader("🥗 Beneficios Nutricionales")
            for benefit in recipe_data["nutritional_benefits"]:
                st.markdown(f"• {benefit}")

        st.divider()

        # Controles de audio con gTTS y pygame
        st.subheader("🎵 Audio de la Receta")

        # Estado actual
        audio_status = st.session_state.get('audio_status', 'stopped')

        col1, col2, col3 = st.columns(3)

        with col1:
            if audio_status == 'stopped':
                button_text = "🔊 Reproducir"
                button_type = "primary"
            elif audio_status == 'playing':
                button_text = "⏸️ Pausar"
                button_type = "secondary"
            else:  # paused
                button_text = "▶️ Reanudar"
                button_type = "primary"

            if st.button(button_text, type=button_type, use_container_width=True):
                control_audio()

        with col2:
            if st.button("⏹️ Detener", type="secondary", use_container_width=True):
                stop_audio_complete()

        with col3:
            if st.button("🔄 Reiniciar", type="secondary", use_container_width=True):
                restart_audio()

        # Indicador de estado
        if audio_status == 'playing':
            st.success("🎵 Reproduciendo audio...")
        elif audio_status == 'paused':
            st.warning("⏸️ Audio pausado")
        elif audio_status == 'stopped':
            st.info("⏹️ Audio detenido")

        # Barra de progreso (simulada)
        if audio_status in ['playing', 'paused']:
            try:
                # Intentar obtener posición del audio (si pygame lo soporta)
                if pygame.mixer.music.get_busy():
                    # Nota: pygame no tiene método directo para obtener posición
                    st.info("Audio en reproducción...")
            except:
                pass
    elif submit_button and uploaded_file is None:
        st.warning("Por favor, sube una imagen primero.")

if __name__ == "__main__":
    main()