import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

# Folder structure
folders = [
    "assets/images/hero",
    "assets/images/priorities",
    "assets/images/endorsements",
    "assets/images/logos",
    "assets/images/misc"
]

for folder in folders:
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)

# Generate local SVG placeholders that mimic the images
def create_svg(path, width, height, text, bg_color="#e0e0e0", text_color="#777777"):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <rect width="100%" height="100%" fill="{bg_color}"/>
  <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-family="sans-serif" font-size="{min(width, height) // 8}px" fill="{text_color}">{text}</text>
</svg>"""
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(svg)

# The local paths we want to map to
image_map = {
    "https://static.wixstatic.com/media/2f6bfb_f2d65011933c4eb392dafb592f6d2f39~mv2.jpg/v1/fill/w_1899,h_670,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_f2d65011933c4eb392dafb592f6d2f39~mv2.jpg": "assets/images/hero/hero-megan-cotter.jpg",
    "https://static.wixstatic.com/media/2f6bfb_76551b93f1b4433ca441315fcb1c7dbf~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_1400262194.jpg": "assets/images/priorities/priority-energy.jpg",
    "https://static.wixstatic.com/media/2f6bfb_b5d6e1db0c004245b58c704e7492c184~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_1863583696.jpg": "assets/images/priorities/priority-healthcare.jpg",
    "https://static.wixstatic.com/media/2f6bfb_100344b58e724a87a275465e6d6d1b28~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_50567794.jpg": "assets/images/priorities/priority-forests.jpg",
    "https://static.wixstatic.com/media/2f6bfb_90cf1b1510e94bbd8b2d41fc53c15144~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_2038753229.jpg": "assets/images/priorities/priority-housing.jpg",
    "https://static.wixstatic.com/media/2f6bfb_9f43fc168d194565a9522b109e860959~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/Chariho%20middle%20school.jpg": "assets/images/priorities/priority-schools.jpg",
    "https://static.wixstatic.com/media/2f6bfb_584eb2e3a12a4f4d9a2d04a625a6b0c6~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_584eb2e3a12a4f4d9a2d04a625a6b0c6~mv2.png": "assets/images/endorsements/endorsement-1.png",
    "https://static.wixstatic.com/media/2f6bfb_8109d9361db441b898950d249f394462~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_8109d9361db441b898950d249f394462~mv2.png": "assets/images/endorsements/endorsement-2.png",
    "https://static.wixstatic.com/media/2f6bfb_d8f7637db6f849d4beba7549419cf9cc~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_d8f7637db6f849d4beba7549419cf9cc~mv2.png": "assets/images/endorsements/endorsement-3.png",
    "https://static.wixstatic.com/media/2f6bfb_4b31a89c9e7845f0ba4b8e7343e8d712~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_4b31a89c9e7845f0ba4b8e7343e8d712~mv2.png": "assets/images/endorsements/endorsement-4.png",
    "https://static.wixstatic.com/media/2f6bfb_6c8d1844b2f24c3a886a11e4c767f400~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_6c8d1844b2f24c3a886a11e4c767f400~mv2.png": "assets/images/endorsements/endorsement-5.png",
    "https://static.wixstatic.com/media/2f6bfb_009139f41b214a1dbb80b2d6a541703e~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_009139f41b214a1dbb80b2d6a541703e~mv2.png": "assets/images/endorsements/endorsement-6.png",
    "https://static.wixstatic.com/media/2f6bfb_c0e0b3c6628b49e69c17c80521e8e20e~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_c0e0b3c6628b49e69c17c80521e8e20e~mv2.png": "assets/images/endorsements/endorsement-7.png",
    "https://static.wixstatic.com/media/2f6bfb_9742d4a13e7146529712a6136d339396~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_9742d4a13e7146529712a6136d339396~mv2.png": "assets/images/endorsements/endorsement-8.png",
    "https://static.wixstatic.com/media/2f6bfb_10010834160447ecbfbf6b1462002f23~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_10010834160447ecbfbf6b1462002f23~mv2.png": "assets/images/endorsements/endorsement-9.png",
    "https://static.wixstatic.com/media/2f6bfb_a4055f756eb142fdbaf9b28b2612b588~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_a4055f756eb142fdbaf9b28b2612b588~mv2.png": "assets/images/endorsements/endorsement-10.png"
}

# Create SVG Placeholders with the target file extensions (the browser will still render them as images)
create_svg("assets/images/priorities/priority-energy.jpg", 300, 300, "Energy")
create_svg("assets/images/priorities/priority-healthcare.jpg", 300, 300, "Healthcare")
create_svg("assets/images/priorities/priority-forests.jpg", 300, 300, "Forests")
create_svg("assets/images/priorities/priority-housing.jpg", 300, 300, "Affordability")
create_svg("assets/images/priorities/priority-schools.jpg", 300, 300, "Schools")

# Create Endorsement Logos
for i in range(1, 11):
    create_svg(f"assets/images/endorsements/endorsement-{i}.png", 200, 200, f"Logo {i}")

print("Local SVGs generated.")

# Copy the wide megan shot to hero folder
import shutil
shutil.copy("images/megan-wide.png", "assets/images/hero/hero-megan-cotter.jpg")

# Replace in HTML
html_file = os.path.join(ROOT, "index.html")
with open(html_file, "r", encoding="utf-8") as f:
    html = f.read()

count = 0
for url, local_path in image_map.items():
    html = html.replace(url, local_path)
    count += 1

with open(html_file, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Replaced {count} image URLs in index.html.")
