# Image Optimizer CLI

Klasördeki resimleri yeniden boyutlandırır ve sıkıştırır. JPEG/PNG destekler.

## Kurulum
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Kullanım
```bash
python optimize_images.py ./input --out ./optimized --max_width 1600 --quality 80 --keep_exif
```
