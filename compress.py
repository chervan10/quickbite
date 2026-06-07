from PIL import Image
import glob
import os

source_dir = r"C:\Users\Chervan\.gemini\antigravity\brain\53abea33-5264-45bf-99d5-8bf716691060"
dest_dir = r"c:\Users\Chervan\QUICKBITE\assets"

files = [
    ("frango_icon_*.png", "frango_grelhado.png"),
    ("matapa_icon_*.png", "matapa.png"),
    ("peixe_icon_*.png", "peixe_frito.png"),
    ("feijao_icon_*.png", "feijao_arroz.png"),
    ("hotdog_icon_*.png", "hot_dog.png"),
    ("hamburger_icon_*.png", "hamburger.png"),
    ("sumo_icon_*.png", "sumo_natural.png"),
    ("agua_icon_*.png", "agua_mineral.png"),
]

for pattern, out_name in files:
    matches = glob.glob(os.path.join(source_dir, pattern))
    if matches:
        img_path = matches[-1] # get the latest
        img = Image.open(img_path)
        img.thumbnail((300, 300))
        out_path = os.path.join(dest_dir, out_name)
        img.save(out_path, "PNG", optimize=True)
        print(f"Compressed {out_name}")
