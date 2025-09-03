import streamlit as st
from rembg import remove
from PIL import Image
import io

# =========================
# Page configuration
# =========================
st.set_page_config(page_title="Photo Background Editor", page_icon="🎨", layout="centered")

# =========================
# CSS Styling
# =========================
st.markdown("""
<style>
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 12px;
    padding: 0.6em 1.2em;
    font-size: 1em;
}
.stButton>button:hover {
    background-color: #45a049;
}
</style>
""", unsafe_allow_html=True)

# =========================
# Title
# =========================
st.title("🎨 Photo Background Editor ")
st.write("Upload an image, remove its background, select a new background color, and download the result.")

# =========================
# Background color options
# =========================
color_options = {
    "White": (255, 255, 255),
    "Red": (255, 0, 0),
    "Green": (0, 255, 0),
    "Blue": (0, 0, 255),
    "Yellow": (255, 255, 0),
    "Black": (0, 0, 0),
    "Gray": (128, 128, 128)
}

# =========================
# Session state initialization
# =========================
if "original_image" not in st.session_state:
    st.session_state.original_image = None
if "edited_image" not in st.session_state:
    st.session_state.edited_image = None

# =========================
# Sidebar controls
# =========================
st.sidebar.header("⚙️ Controls")
uploaded_file = st.sidebar.file_uploader("Upload your image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])
selected_color = st.sidebar.selectbox("Select background color", list(color_options.keys()))
process_button = st.sidebar.button("✨ Process Image")
reset_button = st.sidebar.button("🔄 Reset")

# =========================
# Reset functionality
# =========================
if reset_button:
    st.session_state.clear()
    st.success("Reset successful! Please upload a new image to continue.")

# =========================
# Load uploaded image safely
if uploaded_file is not None:
    try:
        uploaded_file.seek(0)
        file_bytes = uploaded_file.read()
        img = Image.open(io.BytesIO(file_bytes)).convert("RGBA")
        st.session_state.original_image = img
    except Exception as e:
        st.error(f"❌ Failed to load image: {e}")

# Display original image
if st.session_state.original_image is not None:
    st.subheader("📷 Original Image")
    st.image(st.session_state.original_image, use_container_width=True)

# =========================
# Process image using rembg + ONNX
if process_button and st.session_state.original_image is not None:
    with st.spinner("Removing background..."):
        try:
            # Convert original image to bytes
            buf = io.BytesIO()
            st.session_state.original_image.save(buf, format="PNG")
            input_bytes = buf.getvalue()

            # Remove background directly
            result_bytes = remove(input_bytes)

            # Load processed image
            img_no_bg = Image.open(io.BytesIO(result_bytes)).convert("RGBA")

            # Apply selected background color
            bg_rgb = color_options[selected_color]
            color_bg = Image.new("RGBA", img_no_bg.size, bg_rgb + (255,))
            final_image = Image.alpha_composite(color_bg, img_no_bg).convert("RGB")

            # Save final image to session state
            st.session_state.edited_image = final_image

            st.success(f"✅ Background changed to {selected_color}")
            st.image(final_image, use_container_width=True)

            # Download button
            buf2 = io.BytesIO()
            final_image.save(buf2, format="JPEG")
            st.download_button(
                label="💾 Download Edited Image",
                data=buf2.getvalue(),
                file_name="edited_image.jpg",
                mime="image/jpeg"
            )

        except Exception as e:
            st.error(f"❌ Error processing image: {e}")

elif process_button and st.session_state.original_image is None:
    st.warning("⚠️ Please upload an image first.")
