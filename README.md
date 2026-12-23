# 🐄 Detección de bovinos con YOLOv8

**Detección de ganado en imágenes y video mediante transfer learning sobre un dataset propio, con un prototipo de alerta de fiebre basado en datos simulados** · Brandon Uriel García Sánchez

[![Demo](https://img.shields.io/badge/Demo-GitHub_Pages-ff2e3a?style=flat-square&logo=githubpages&logoColor=0a0a0b)](https://catoxp.github.io/deteccion-bovinos-cnn/)
[![Python](https://img.shields.io/badge/Python-17171a?style=flat-square&logo=python&logoColor=ff2e3a)](#)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-17171a?style=flat-square)](#)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-17171a?style=flat-square&logo=scikitlearn&logoColor=ff2e3a)](#)
[![React](https://img.shields.io/badge/React-17171a?style=flat-square&logo=react&logoColor=ff2e3a)](#)
[![Portafolio](https://img.shields.io/badge/Portafolio-CatoXP-f2ede3?style=flat-square&logo=github&logoColor=0a0a0b)](https://github.com/CatoXP/portfolio-data-science)

Proyecto académico · Universidad Nacional Rosario Castellanos · Ciencias de Datos para Negocios · 2026

![Predicciones del modelo en imágenes de validación](runs/detect/bovinos/val_batch0_pred.jpg)

## En resumen

- Dataset propio de **391 imágenes**, recolectadas y etiquetadas manualmente: 273 de entrenamiento, 78 de validación y 40 de prueba.
- El detector alcanza un **mAP50 de 0.85** en validación, con entrenamiento completo en CPU (1.7 horas).
- El módulo de temperatura es un **prototipo evaluado con datos simulados**; valida el flujo, no un diagnóstico clínico.

## 1. Detección con YOLOv8

Se partió de `yolov8n` preentrenado, la variante más ligera de la familia, con ajuste fino de 50 épocas para una sola clase: bovino.

| Métrica (78 imágenes de validación) | Resultado | Interpretación |
|---|---|---|
| Precisión | **0.818** | 82% de las detecciones corresponden a un bovino |
| Recall | **0.847** | Se detecta 85% de los bovinos presentes |
| mAP50 | **0.850** | Precisión media con un solapamiento mínimo de 50% |
| mAP50-95 | **0.617** | Precisión media con criterios de localización más estrictos |

![Curvas de entrenamiento](resultados_entrenamiento.png)

> **Limitación:** parte del dataset son cuadros extraídos de video, con escenas similares en entrenamiento (46) y validación
> (17). Las métricas pueden ser optimistas y requieren confirmación en un entorno distinto.

El detalle está en el [notebook de entrenamiento](Red%20neuronal%20CNN%20Bovinos/Entrenamiento%20de%20Red%20Neuronal%20Bovinos.ipynb) y en [`runs/detect/bovinos`](runs/detect/bovinos).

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

- La calidad y el volumen del dataset son el principal factor de mejora del detector.
- Las métricas obtenidas con datos simulados validan el flujo de trabajo, no su desempeño en campo.
- La inferencia en video presenta retos adicionales: desenfoque por movimiento, cambios de iluminación e inestabilidad entre cuadros.

## Siguientes pasos

- Evaluar el modelo en el conjunto de prueba (40 imágenes).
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
└── *.pdf                        informe y presentación del proyecto
```

---
<sub>Proyecto académico. No sustituye el diagnóstico veterinario. · Parte de mi [portafolio](https://github.com/CatoXP/portfolio-data-science)</sub>
