import streamlit as st
from PIL import Image
import utils
from gtts import gTTS
import tempfile
import os

def read_recipe_aloud(recipe_data):
    """Lee la receta en voz alta usando gTTS y muestra el reproductor en la app"""
    try:
        # Construir el texto completo de la receta
        text_parts = []

        # Título
        text_parts.append(f"Receta: {recipe_data['recipe_name']}.")

        # Descripción
        text_parts.append(recipe_data['description'])

        # Ingredientes
        ingredients_text = "Ingredientes: "
        for ing in recipe_data["recipe_ingredients"]:
            ingredients_text += f"{ing['quantity']} {ing['name']}, "
        ingredients_text = ingredients_text.rstrip(", ") + "."
        text_parts.append(ingredients_text)

        # Instrucciones
        text_parts.append("Instrucciones:")
        for i, step in enumerate(recipe_data["instructions"]):
            text_parts.append(f"Paso {i+1}: {step}.")

        # Pro tips si existen
        if recipe_data.get("pro_tips"):
            text_parts.append("Consejos profesionales:")
            for tip in recipe_data["pro_tips"]:
                text_parts.append(tip)

        # Beneficios nutricionales si existen
        if recipe_data.get("nutritional_benefits"):
            text_parts.append("Beneficios nutricionales:")
            for benefit in recipe_data["nutritional_benefits"]:
                text_parts.append(benefit)

        # Unir todo el texto
        full_text = " ".join(text_parts)

        # Crear archivo temporal y generar audio
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
            filename = temp_file.name

        tts = gTTS(text=full_text, lang='es', slow=False)
        tts.save(filename)

        # Leer el archivo de audio en bytes para st.audio
        with open(filename, 'rb') as audio_file:
            audio_bytes = audio_file.read()

        # Eliminar el archivo temporal
        os.unlink(filename)

        # Mostrar el reproductor de audio en la aplicación
        st.audio(audio_bytes, format='audio/mp3')

        st.success("🎵 Audio generado correctamente. Haz clic en el reproductor para escuchar la receta.")

    except Exception as e:
        st.error(f"Error generando audio: {e}")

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

        # Botón para leer la receta en voz alta
        st.subheader("🎵 Leer Receta en Voz Alta")

        if st.button("🔊 Leer en Voz Alta", type="primary", use_container_width=True):
            with st.spinner("Generando audio de la receta... 🎵"):
                read_recipe_aloud(recipe_data)
    elif submit_button and uploaded_file is None:
        st.warning("Por favor, sube una imagen primero.")

if __name__ == "__main__":
    main()