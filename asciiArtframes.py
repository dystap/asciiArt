from PIL import Image
from pathlib import Path
import cv2, os, time

def extractFrames(videoPath, outputFolder):
    cap = cv2.VideoCapture(videoPath)
    if not cap.isOpened():
        print(f"Error: Can't open video {videoPath}, please try again")
        return

    frameCount = 0
    while True:
        success, frame = cap.read()
        if not success:
            break #if not success  = no more frames
        frameFilename = os.path.join(outputFolder, f"frame_{frameCount:04d}.jpg")
        cv2.imwrite(frameFilename, frame)
        frameCount += 1

    cap.release()
    print(f"Successfully extracted {frameCount} to '{outputFolder}' :3")


def video_to_ascii_art(delay, folder_path, output_width): 
    fileCount = sum(1 for item in folder_path.iterdir() if item.is_file())
    for file in range(fileCount):
        image_path = f"frames/frame_{file:04d}.jpg"
        img = Image.open(image_path)
        aspect_ratio = img.height/img.width
        output_height = int(aspect_ratio * output_width)

        img = img.resize((output_width, output_height))
        ascii_chars = "@%#*+=-:."
        ascii_image = ""

        for y in range(output_height):
                for x in range(output_width):
                    r, g, b = img.getpixel((x, y))[:3] 
                    intensity = (r + g + b) / 3 
                    char_index = int(intensity / 255 * (len(ascii_chars) - 1))
                    current_char = ascii_chars[char_index]
                    ascii_image += f"\033[38;2;{r};{g};{b}m{current_char}\033[0m"
                ascii_image += "\n"+"  "      
        print(ascii_image)
        time.sleep(delay)
        os.system('cls')
        

folder_path = Path("frames")
output_width = 150

extractFrames('video/placeholder.mp4', 'frames') #replace and put your image name
video_to_ascii_art(0.001, folder_path, output_width)