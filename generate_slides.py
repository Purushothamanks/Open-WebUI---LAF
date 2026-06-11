from PIL import Image, ImageDraw, ImageFont
import os

# Create directory for slides
os.makedirs('slides', exist_ok=True)

# Configuration
width, height = 1920, 1080
bg_color = (15, 17, 26)  # Deep Dark Blue/Grey
text_color = (230, 230, 230)
accent_color = (0, 122, 255) # Sleek Blue

slides_data = [
    {"title": "OPEN WEBUI", "subtitle": "Pure Focus. Zero Distraction."},
    {"title": "MINIMALIST DESIGN", "subtitle": "Logo-Free Interface. Maximum Clarity."},
    {"title": "LOCAL INTELLIGENCE", "subtitle": "Powered by Llama 3 on AWS."},
    {"title": "ZERO-UI SOVEREIGNTY", "subtitle": "Private. Secure. Fully Encrypted."},
    {"title": "GET STARTED", "subtitle": "98.89.32.42.nip.io\nDeveloped by Purushothaman"}
]

def create_slide(index, title, subtitle):
    img = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Use a basic font (defaulting to DejaVuSans usually present on Linux)
    try:
        font_title = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 100)
        font_sub = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 50)
    except:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    # Draw Title
    w_t = draw.textlength(title, font=font_title)
    draw.text(((width-w_t)/2, height/2 - 100), title, font=font_title, fill=accent_color)
    
    # Draw Subtitle
    lines = subtitle.split('\n')
    for i, line in enumerate(lines):
        w_s = draw.textlength(line, font=font_sub)
        draw.text(((width-w_s)/2, height/2 + 20 + (i*60)), line, font=font_sub, fill=text_color)
    
    img.save(f'slides/slide_{index:02d}.png')

for i, data in enumerate(slides_data):
    create_slide(i, data['title'], data['subtitle'])

print("Slides generated successfully in /slides directory.")
