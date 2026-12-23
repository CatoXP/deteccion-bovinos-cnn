# 🐄 Detección de bovinos con YOLOv8

**Un detector que encuentra vacas en fotos y video, entrenado con un dataset que armé y etiqueté a mano, más un prototipo que simula cómo avisar si un animal tiene fiebre** · Brandon Uriel García Sánchez

[![Demo](https://img.shields.io/badge/Demo-GitHub_Pages-ff2e3a?style=flat-square&logo=githubpages&logoColor=0a0a0b)](https://catoxp.github.io/deteccion-bovinos-cnn/)
[![Python](https://img.shields.io/badge/Python-17171a?style=flat-square&logo=python&logoColor=ff2e3a)](#)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-17171a?style=flat-square)](#)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-17171a?style=flat-square&logo=scikitlearn&logoColor=ff2e3a)](#)
[![React](https://img.shields.io/badge/React-17171a?style=flat-square&logo=react&logoColor=ff2e3a)](#)
[![Portafolio](https://img.shields.io/badge/Portafolio-CatoXP-f2ede3?style=flat-square&logo=github&logoColor=0a0a0b)](https://github.com/CatoXP/portfolio-data-science)

Proyecto académico · Universidad Nacional Rosario Castellanos · Ciencias de Datos para Negocios · 2026

![Predicciones del modelo en imágenes de validación](runs/detect/bovinos/val_batch0_pred.jpg)

## En resumen

- **391 imágenes** recolectadas y etiquetadas a mano, divididas en 273 de entrenamiento, 78 de validación y 40 de prueba.
- El detector alcanza **mAP50 de 0.85** en validación, entrenado en una computadora sin tarjeta gráfica (1.7 horas en CPU).
- La parte de temperatura **es un prototipo con datos simulados**. Sirve para probar la idea, no para diagnosticar animales.

## 1. Detección con YOLOv8

Partí de `yolov8n`, el modelo más ligero de la familia, y lo ajusté durante 50 épocas para una sola clase: bovino.

| Métrica (78 imágenes de validación) | Resultado | Qué quiere decir |
|---|---|---|
| Precisión | **0.818** | De cada 100 recuadros que marca, unos 82 sí son vacas |
| Recall | **0.847** | De cada 100 vacas que hay, encuentra unas 85 |
| mAP50 | **0.850** | Resumen de las dos anteriores |
| mAP50-95 | **0.617** | Lo mismo, pero exigiendo recuadros muy exactos |

![Curvas de entrenamiento](resultados_entrenamiento.png)

> Una parte de las fotos son cuadros del mismo video, y hay cuadros parecidos tanto en entrenamiento como en validación
> (46 y 17). Por eso estos números son optimistas: en un rancho distinto lo normal es que bajen.

El detalle está en el [notebook de entrenamiento](Red%20neuronal%20CNN%20Bovinos/Entrenamiento%20de%20Red%20Neuronal%20Bovinos.ipynb) y en [`runs/detect/bovinos`](runs/detect/bovinos).

## 2. Prototipo de temperatura (datos simulados)

La idea: medir con un sensor infrarrojo MLX90614 la zona del ojo, donde hay poco pelo, y avisar si la temperatura parece de fiebre.

> ⚠️ **Los datos de esta parte son generados por computadora**, tanto los 400 registros iniciales como los 5,000 que se
> agregaron después. No vienen de animales medidos. Los resultados dicen qué tan bien el modelo separa los dos grupos
> que simulé, **no** qué tan bien detectaría una vaca enferma.

| Modelo | Exactitud | Precisión | Recall | ROC-AUC |
|---|---|---|---|---|
| Regresión logística | 0.929 | 0.931 | 0.923 | 0.985 |
| Random Forest | 0.929 | 0.949 | 0.904 | 0.982 |

La regresión logística quedó igual de bien siendo más simple. Notebook: [`MLX90614_Estacion_Pasillo.ipynb`](Modelo%20de%20clasificacion/MLX90614_Estacion_Pasillo.ipynb).

## 3. Demo web

Una página en React que muestra cómo se vería el tablero para un ganadero. **[Abrir la demo](https://catoxp.github.io/deteccion-bovinos-cnn/)**. Los animales y las lecturas que aparecen son de ejemplo.

## Lo que aprendí

- Armar y etiquetar el dataset tomó más trabajo que entrenar el modelo, y es lo que más mueve el resultado.
- Un número alto con datos simulados se ve bien, pero no prueba nada en el mundo real. Hay que decir de dónde salen los datos.
- En video aparecen problemas que en fotos no se notan: cuadros movidos, cambios de luz y detecciones que parpadean.

## Lo que falta

- Medir el resultado final en las 40 imágenes de prueba, que el modelo todavía no ha visto.
- Conseguir lecturas reales de temperatura junto con el diagnóstico de un veterinario.
- Separar los cuadros por video antes de dividir el dataset, para que la validación sea justa.
- Agregar más fotos con poca luz y con vacas encimadas.

## Cómo correrlo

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

> El repositorio pesa porque incluye las fotos. Los notebooks usan rutas de mi computadora; cámbialas por las tuyas.

## Estructura

```
├── Red neuronal CNN Bovinos/    dataset, etiquetas y notebook del detector
├── Modelo de clasificacion/     prototipo de temperatura: datos simulados, notebook y modelos
├── Plataforma/bovino-app/       demo web en React
├── runs/detect/bovinos/         métricas, curvas y pesos del entrenamiento
└── *.pdf                        informe y presentación del proyecto
```

---
<sub>Proyecto educativo. No reemplaza a un veterinario. · Parte de mi [portafolio](https://github.com/CatoXP/portfolio-data-science)</sub>
