from PIL import Image

def image_to_ascii_art(image_path, output_width): 
    img = Image.open(image_path)
    aspect_ratio = img.height/img.width
    output_height = int(aspect_ratio * output_width)

    img = img.resize((output_width, output_height))
    ascii_chars = "@%#*+=-:."
    ascii_image = ""

    for y in range(output_height):
        for x in range(output_width):
            r =  img.getpixel((x,y))
            g =  img.getpixel((x,y))
            b =  img.getpixel((x,y))
            intensity = (r+g+b)/3 #total them then divide for like dark/lightness
            ascii_chars = ascii_chars[int(intensity/255 * (len(ascii_chars)-1))]
            ascii_image += f"\033[;38;2;{r};{g};{b}m{ascii_chars}\033[0m"
            ascii_image += "\n"

    print(ascii_image)
    
image_path = "test2.jpg"
output_width = 100

image_to_ascii_art(image_path, output_width)