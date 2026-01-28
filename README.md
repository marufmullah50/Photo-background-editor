# Photo Background Editor

A simple **Streamlit app** to remove the background of any image and replace it with a solid color. The app uses the **U²-Net ONNX model** for fast and high-quality background removal without any API key.

---

## Features

- Upload **JPG, JPEG, or PNG** images  
- Remove the background automatically  
- Choose a **custom background color**  
- Download the edited image  
- Reset and edit multiple images without restarting the app  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/marufmullah50/Photo-background-editor-Streamlit-App.git
cd photo-background-editor
(Optional) Create a virtual environment:

bash
Copy code
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
Install required packages:

bash
Copy code
pip install -r requirements.txt
How to Use
Run the app:

bash
Copy code
streamlit run app.py
Open the URL shown in the terminal.

Upload your image.

Select a background color.

Click Process Image to remove the background.

Download the edited image.

Use Reset to edit another image.

Requirements
streamlit==1.25.0
Pillow==10.1.0
rembg==2.1.2
onnxruntime==1.16.1

Notes
The first run downloads the U²-Net ONNX model (~176MB) and caches it locally.

Works best with RGB images. CMYK or progressive JPGs may cause issues.

License
This project is licensed under the MIT License.

yaml
Copy code
