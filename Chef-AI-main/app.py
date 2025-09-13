import streamlit as st
from PIL import Image
import utils
import pyttsx3
import threading
import time

def text_to_speech_parts(text_parts, start_index=0):
    """Convierte partes de texto a voz con control de pausa"""
    try:
        engine = pyttsx3.init()
        st.session_state.tts_engine = engine
        st.session_state.tts_running = True

        for i in range(start_index, len(text_parts)):
            if not st.session_state.get('tts_running', True):
                break
            engine.say(text_parts[i])
            engine.runAndWait()
            time.sleep(0.5)  # Pausa entre frases

        st.session_state.tts_running = False
    except Exception as e:
        st.error(f"Error al reproducir audio: {e}")
        st.session_state.tts_running = False

def start_tts(text_parts, start_index=0):
    """Inicia la reproducción en un hilo separado"""
    if 'tts_thread' in st.session_state and st.session_state.tts_thread.is_alive():
        st.session_state.tts_thread.join()  # Esperar que termine el hilo anterior

    st.session_state.tts_running = True
    st.session_state.current_tts_index = start_index
    st.session_state.tts_thread = threading.Thread(target=text_to_speech_parts, args=(text_parts, start_index))
    st.session_state.tts_thread.start()

def stop_tts():
    """Detiene la reproducción"""
    if 'tts_engine' in st.session_state:
        try:
            st.session_state.tts_engine.stop()
        except:
            pass
    st.session_state.tts_running = False

def toggle_tts(text_parts):
    """Alterna entre iniciar/detener reproducción"""
    if st.session_state.get('tts_running', False):
        stop_tts()
    else:
        current_index = st.session_state.get('current_tts_index', 0)
        start_tts(text_parts, current_index)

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

        # Botón para leer en voz alta con control de pausa
        # Construir las partes del texto a leer
        text_parts = []

        # Título de la receta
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

        # Estado del botón
        is_playing = st.session_state.get('tts_running', False)
        button_text = "⏸️ Pausar lectura" if is_playing else "🔊 Leer receta en voz alta"

        if st.button(button_text):
            toggle_tts(text_parts)

        # Mostrar estado de reproducción
        if is_playing:
            st.info("🎵 Reproduciendo audio... Haz clic en 'Pausar' para detener.")
        elif st.session_state.get('current_tts_index', 0) > 0:
            st.success("⏸️ Lectura pausada. Haz clic en 'Leer receta en voz alta' para continuar.")
    elif submit_button and uploaded_file is None:
        st.warning("Por favor, sube una imagen primero.")

if __name__ == "__main__":
    main()