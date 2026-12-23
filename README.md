<p align="center"><a href="slides/bovinos_deck.pdf"><img src="slides/preview.png" width="100%" alt="Presentación: detección de bovinos con YOLO"></a></p>

# Detección de bovinos con YOLO

**Detector de ganado en imágenes y video, entrenado con un dataset propio, con etiquetas auditadas y evaluación en imágenes que el modelo no vio** · Brandon Uriel García Sánchez

[![Presentación](https://img.shields.io/badge/Presentación-PDF-ff2e3a?style=flat-square)](slides/bovinos_deck.pdf)
[![Demo](https://img.shields.io/badge/Demo-GitHub_Pages-ff2e3a?style=flat-square&logo=githubpages&logoColor=0a0a0b)](https://catoxp.github.io/deteccion-bovinos-cnn/)
[![Portafolio](https://img.shields.io/badge/Portafolio-CatoXP-f2ede3?style=flat-square&logo=github&logoColor=0a0a0b)](https://github.com/CatoXP/portfolio-data-science)
![Python](https://img.shields.io/badge/Python-17171a?style=flat-square&logo=python&logoColor=ff2e3a)
![YOLOv8](https://img.shields.io/badge/YOLOv8-17171a?style=flat-square)
![scikit-learn](https://img.shields.io/badge/scikit--learn-17171a?style=flat-square&logo=scikitlearn&logoColor=ff2e3a)
![React](https://img.shields.io/badge/React-17171a?style=flat-square&logo=react&logoColor=ff2e3a)

Proyecto académico · Universidad Nacional Rosario Castellanos · Ciencias de Datos para Negocios · 2026

## En resumen

- **mAP50 de 0.91** en 40 imágenes de prueba, con 92% de recall y 85% de precisión.
- Una **auditoría del dataset** encontró 22 imágenes con ganado sin etiquetar. Corregirlas cambió la medición del mismo modelo de 0.82 a 0.91.
- El ajuste con datos propios supera al modelo general (0.91 contra 0.85), y un modelo más grande no lo mejora.
- El módulo de temperatura es un **prototipo con datos simulados**: valida el flujo, no un diagnóstico clínico.

## 1. Detección

Se partió de `yolov8n` preentrenado, la variante más ligera de la familia, con ajuste fino de 50 épocas para una sola clase: bovino. El dataset
propio tiene 391 imágenes (273 de entrenamiento, 78 de validación y 40 de prueba) e incluye otros animales para evitar confusiones.

![Predicciones del modelo en imágenes de validación](runs/detect/bovinos/val_batch0_pred.jpg)

### Auditoría de etiquetas

Al revisar las imágenes marcadas como "sin bovinos" aparecieron 22 que sí tenían: 13 de entrenamiento, 5 de validación y 4 de prueba. El modelo
los detectaba y la medición lo contaba como error. Las etiquetas nuevas se propusieron con un modelo general más grande, se revisaron una por una
de forma visual y siguen el criterio original: se marcan los animales al frente, no los que están detrás de la cerca. La lista está en
[`etiquetas_corregidas.csv`](Red%20neuronal%20CNN%20Bovinos/etiquetas_corregidas.csv).

### Resultados

| Modelo | Imágenes | Precisión | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| YOLOv8n ajustado, etiquetas originales | 40 de prueba | 0.75 | 0.95 | 0.82 | 0.60 |
| **YOLOv8n ajustado, etiquetas corregidas** | **40 de prueba** | **0.85** | **0.92** | **0.91** | **0.67** |
| YOLOv8n general, sin ajustar | 40 de prueba | 0.74 | 0.84 | 0.85 | 0.64 |
| YOLO11s ajustado con las etiquetas corregidas | 40 de prueba | 0.82 | 0.92 | 0.90 | 0.67 |

En validación, el modelo publicado obtiene un mAP50 de 0.83 con las etiquetas corregidas (0.85 con las originales) y YOLO11s llega a 0.90. Como en
prueba quedan empatados, se conserva el modelo ligero.

![Efecto de corregir las etiquetas](slides/bo_map.png)

> **Límites de la medición.** Son 40 imágenes, así que una diferencia de 0.01 no es concluyente. Diez son cuadros de los mismos videos que se usaron
> para entrenar; sin ellos y sin dos fotos repetidas, el mAP50 es 0.95 (28 imágenes).

Para repetir la medición: `python evaluar.py` dentro de [`Red neuronal CNN Bovinos`](Red%20neuronal%20CNN%20Bovinos). El entrenamiento está en el
[notebook](Red%20neuronal%20CNN%20Bovinos/Entrenamiento%20de%20Red%20Neuronal%20Bovinos.ipynb), y sus curvas, en [`runs/detect/bovinos`](runs/detect/bovinos).

## 2. Prototipo de temperatura (datos simulados)

Propuesta de estación de pasillo con un sensor infrarrojo MLX90614 que mide la zona periocular y clasifica la lectura como normal o febril.

> ⚠️ **Los datos de este módulo son simulados**, tanto los 400 registros iniciales como los 5,000 adicionales. Las métricas
> miden la separación entre dos distribuciones generadas y no representan desempeño clínico en animales.

| Modelo | Exactitud | Precisión | Recall | ROC-AUC |
|---|---|---|---|---|
| Regresión logística | 0.929 | 0.931 | 0.923 | 0.985 |
| Random Forest | 0.929 | 0.949 | 0.904 | 0.982 |

La regresión logística iguala el desempeño del ensamble con mayor simplicidad e interpretabilidad. Notebook: [`MLX90614_Estacion_Pasillo.ipynb`](Modelo%20de%20clasificacion/MLX90614_Estacion_Pasillo.ipynb).

## 3. Demo web

Tablero de monitoreo en React orientado al productor ganadero. **[Abrir la demo](https://catoxp.github.io/deteccion-bovinos-cnn/)**. Los animales y las lecturas mostrados son de ejemplo.

## Conclusiones

- Revisar los datos cambió más el resultado que cambiar de modelo.
- Las métricas obtenidas con datos simulados validan el flujo de trabajo, no su desempeño en campo.
- La inferencia en video presenta retos adicionales: desenfoque por movimiento, cambios de iluminación e inestabilidad entre cuadros.

## Siguientes pasos

- Incorporar lecturas reales de temperatura con diagnóstico veterinario.
- Dividir el dataset por video de origen para evitar fuga de información.
- Ampliar el dataset con baja iluminación y oclusiones.

## Ejecución

```bash
git clone --depth 1 https://github.com/CatoXP/deteccion-bovinos-cnn.git
cd deteccion-bovinos-cnn
pip install ultralytics opencv-python scikit-learn pandas matplotlib seaborn jupyter
```

```python
from ultralytics import YOLO

modelo = YOLO("runs/detect/bovinos/weights/best.pt")
modelo.predict("tu_foto.jpg", conf=0.5, save=True)
```

La demo web: `cd Plataforma/bovino-app && npm install && npm run dev`.

> El repositorio incluye el dataset completo. Las rutas de los notebooks son locales y deben ajustarse antes de ejecutarlos.

## Estructura

```
├── Red neuronal CNN Bovinos/    dataset, etiquetas y notebook del detector
├── Modelo de clasificacion/     prototipo de temperatura: datos simulados, notebook y modelos
├── Plataforma/bovino-app/       demo web en React
├── runs/detect/bovinos/         métricas, curvas y pesos del entrenamiento
├── slides/                      presentación en PDF y PowerPoint
└── *.pdf                        informe y presentación originales
```

---
<sub>Proyecto académico. No sustituye el diagnóstico veterinario. · Parte de mi [portafolio](https://github.com/CatoXP/portfolio-data-science)</sub>
