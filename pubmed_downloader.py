import os, ssl, certifi, time
from Bio import Entrez
import pandas as pd

# --- Configurar certificados SSL ---
os.environ['SSL_CERT_FILE'] = certifi.where()
ssl._create_default_https_context = ssl.create_default_context

# --- Configurar Entrez ---
Entrez.email = "ejemplo@gmail.com"  # a veces si necesario
Entrez.api_key = None  #  dejarlo en None, o poner tu API key de NCBI si tienes una


# --- Buscar artículos en PubMed ---
def buscar_pubmed(query, max_resultados=10):
    print(f"🔎 Buscando artículos para: {query}")
    for intento in range(3):  # reintenta hasta 3 veces si hay error
        try:
            handle = Entrez.esearch(db="pubmed", term=query, retmax=max_resultados, sort="relevance")
            record = Entrez.read(handle)
            handle.close()
            return record["IdList"]
        except Exception as e:
            print(f"⚠️ Error al buscar (intento {intento + 1}/3): {e}")
            time.sleep(3)
    raise RuntimeError("Error persistente al conectar con PubMed")


# --- Descargar resúmenes de artículos ---
def descargar_articulos(query, max_resultados=10):
    ids = buscar_pubmed(query, max_resultados)
    if not ids:
        print("❌ No se encontraron artículos para esa búsqueda.")
        return pd.DataFrame()

    print(f"📥 Descargando {len(ids)} artículos...")
    handle = Entrez.efetch(db="pubmed", id=ids, rettype="abstract", retmode="xml")
    records = Entrez.read(handle)
    handle.close()

    articulos = []
    for rec in records['PubmedArticle']:
        try:
            titulo = rec['MedlineCitation']['Article']['ArticleTitle']
            resumen = rec['MedlineCitation']['Article']['Abstract']['AbstractText'][0]
            autores = ", ".join(
                [a['LastName'] for a in rec['MedlineCitation']['Article']['AuthorList'] if 'LastName' in a])
            articulos.append({"Titulo": titulo, "Autores": autores, "Resumen": resumen})
        except Exception:
            continue

    df = pd.DataFrame(articulos)
    print(f"✅ {len(df)} artículos descargados exitosamente.")
    return df
