import pandas as pd
import nltk
from nltk.corpus import stopwords
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter
import re

# Asegurar recursos NLTK
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

def analizar_textos(archivo_csv):
    # Leer el CSV
    df = pd.read_csv(archivo_csv)

    # Normalizar nombres de columnas a minúsculas
    df.columns = [c.lower().strip() for c in df.columns]

    # Intentar detectar cuál columna contiene los textos (resúmenes)
    posibles_columnas = ["resumen", "abstract", "summary"]
    columna_texto = None
    for c in posibles_columnas:
        if c in df.columns:
            columna_texto = c
            break

    if not columna_texto:
        print("⚠️ No se encontró ninguna columna de texto ('resumen', 'abstract', 'summary').")
        print("Columnas disponibles:", df.columns.tolist())
        return

    # Combinar todos los resúmenes
    textos = " ".join(df[columna_texto].dropna().astype(str).tolist())

    # Preprocesamiento básico
    textos = re.sub(r"[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ\s]", "", textos)
    palabras = nltk.word_tokenize(textos.lower())

    # Filtrar stopwords
    stop_words = set(stopwords.words("english")) | set(stopwords.words("spanish"))
    palabras_filtradas = [p for p in palabras if p not in stop_words and len(p) > 2]

    # Contar palabras
    freq = Counter(palabras_filtradas)
    comunes = freq.most_common(15)

    # Mostrar palabras más frecuentes
    print("\n Palabras más frecuentes:")
    for palabra, cuenta in comunes:
        print(f"{palabra}: {cuenta}")

    # Generar nube de palabras
    print("\n Generando nube de palabras...")
    nube = WordCloud(width=800, height=400, background_color="white").generate(" ".join(palabras_filtradas))
    plt.imshow(nube, interpolation="bilinear")
    plt.axis("off")
    plt.show()

    # Histograma de palabras frecuentes
    palabras, cuentas = zip(*comunes)
    plt.bar(palabras, cuentas)
    plt.title("Términos más frecuentes")
    plt.xticks(rotation=45)
    plt.show()
