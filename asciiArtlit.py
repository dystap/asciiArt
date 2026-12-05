import streamlit as st
from PIL import Image
from pathlib import Path
import os
import time

st.title("Happy birthday el yui")
# Sidebar thing
st.sidebar.header("Video ettings")
output_width = st.sidebar.slider("ASCII video Width (Columns)", 50, 200, 100)
delay = st.sidebar.slider("Delay/fps", 0.0, 0.1, 0.01, 0.005)

folder_path = Path("frames")

if folder_path.exists() and any(folder_path.iterdir()):
    fileCount = sum(1 for item in folder_path.iterdir() if item.is_file())
    if st.button("Click here"):
        ascii_placeholder = st.empty()
        ascii_chars = "@%#*+=-:."
        
        for file in range(fileCount):
            image_path = f"frames/frame_{file:04d}.jpg"
            if not os.path.exists(image_path):
                break
            img = Image.open(image_path)
            aspect_ratio = img.height / img.width
            output_height = int(aspect_ratio * output_width * 0.55) #for browser font
            img = img.resize((output_width, output_height))
            ascii_html = ""
            
            for y in range(output_height):
                for x in range(output_width):
                    r, g, b = img.getpixel((x, y))[:3]
                    intensity = (r + g + b) / 3
                    char_index = int(intensity / 255 * (len(ascii_chars) - 1))
                    current_char = ascii_chars[char_index]
                    ascii_html += f"<span style='color: rgb({r},{g},{b});'>{current_char}</span>"
                ascii_html += "<br>"
            
            # black background area
            ascii_placeholder.markdown(
                f"<div style='background-color: black; padding: 10px; font-family: monospace; font-size: 6px; line-height: 1;'>{ascii_html}</div>",
                unsafe_allow_html=True
            )
            time.sleep(delay)
else:
    st.warning("this is tweaking, ask fio to fix lmao")