import argparse, os
from PIL import Image

def process_image(in_path, out_path, max_width=None, quality=85, keep_exif=False):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with Image.open(in_path) as im:
        exif = im.info.get("exif") if keep_exif else None
        if max_width and im.width > max_width:
            ratio = max_width / float(im.width)
            new_size = (int(im.width * ratio), int(im.height * ratio))
            im = im.resize(new_size, Image.LANCZOS)
        fmt = "JPEG" if im.format in ("JPEG","JPG") else ("PNG" if im.format=="PNG" else "JPEG")
        save_kwargs = {"optimize": True, "quality": quality} if fmt=="JPEG" else {"optimize": True}
        if exif and fmt=="JPEG":
            save_kwargs["exif"] = exif
        im.convert("RGB").save(out_path, fmt, **save_kwargs)

def main():
    ap = argparse.ArgumentParser(description="Image Optimizer CLI")
    ap.add_argument("input", help="Girdi klasörü")
    ap.add_argument("--out", default="./optimized", help="Çıktı klasörü")
    ap.add_argument("--max_width", type=int, default=None, help="Maksimum genişlik")
    ap.add_argument("--quality", type=int, default=82, help="JPEG kalite (1-95)")
    ap.add_argument("--keep_exif", action="store_true", help="EXIF bilgisini koru (JPEG)")
    args = ap.parse_args()

    for root, _, files in os.walk(args.input):
        for fn in files:
            if fn.lower().endswith((".jpg",".jpeg",".png")):
                in_path = os.path.join(root, fn)
                rel = os.path.relpath(in_path, args.input)
                out_path = os.path.join(args.out, rel)
                process_image(in_path, out_path, args.max_width, args.quality, args.keep_exif)
                print("Optimized:", rel)

if __name__ == "__main__":
    main()
