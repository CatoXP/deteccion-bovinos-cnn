"""Mide el detector en los conjuntos de validación y prueba.

Uso:  python evaluar.py            (desde esta carpeta)
Requiere: pip install ultralytics
"""
from pathlib import Path
import tempfile

import yaml
from ultralytics import YOLO

AQUI = Path(__file__).resolve().parent
PESOS = AQUI.parent / "runs" / "detect" / "bovinos" / "weights" / "best.pt"

# data.yaml trae rutas de la computadora donde se entrenó; aquí se arma uno con rutas de esta carpeta.
datos = {"path": str(AQUI / "dataset"), "train": "train/images", "val": "val/images", "test": "test/images", "names": {0: "bovino"}}
archivo = Path(tempfile.mkdtemp()) / "bovinos.yaml"
archivo.write_text(yaml.safe_dump(datos, allow_unicode=True), encoding="utf-8")

modelo = YOLO(PESOS)
for grupo in ("val", "test"):
    r = modelo.val(data=str(archivo), split=grupo, imgsz=640, device="cpu", plots=False, verbose=False).results_dict
    print(f"{grupo:5s} precisión {r['metrics/precision(B)']:.3f}  recall {r['metrics/recall(B)']:.3f}  "
          f"mAP50 {r['metrics/mAP50(B)']:.3f}  mAP50-95 {r['metrics/mAP50-95(B)']:.3f}")
