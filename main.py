from pubmed_downloader import descargar_articulos
from nlp_analyzer import analizar_textos

def main():
    print("=== Análisis automático de artículos sobre enfermedades virales en plantas ===")
    query = input("🔍 Ingrese palabras clave para buscar en PubMed: ")
    max_resultados = int(input("¿Cuántos artículos desea descargar?: "))

    #  Descargar artículos
    df = descargar_articulos(query, max_resultados)

    # Si se descargaron artículos, guardarlos
    if not df.empty:
        df.to_csv("articulos.csv", index=False, encoding='utf-8')
        print("💾 Artículos guardados en 'articulos.csv' correctamente.")

        #  Analizar textos
        print("Iniciando análisis NLP...")
        analizar_textos("articulos.csv")
    else:
        print("⚠️ No se descargaron artículos, no se puede continuar con el análisis.")

if __name__ == "__main__":
    main()
