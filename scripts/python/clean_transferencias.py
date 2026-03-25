"""
Padronização de nomes de executores na base de controle de Transferências Especiais.

Lê a base consolidada e o mapeamento de UOs (Unidades Orçamentárias), substitui os
nomes de executor pelo nome padronizado e salva o resultado em data/processed/.
"""

import os
import pandas as pd
from datetime import date
from config import PROXY_URL, NO_PROXY, DATA_RAW_DIR, DATA_PROCESSED_DIR

# Configura proxy institucional
os.environ["HTTP_PROXY"] = PROXY_URL
os.environ["HTTPS_PROXY"] = PROXY_URL
os.environ["NO_PROXY"] = NO_PROXY


def salvar_planilha(df: pd.DataFrame, nome_base: str, pasta_destino: str) -> str:
    """Salva um DataFrame como Excel com nome datado (DD-MM-AA)."""
    data_hoje = date.today().strftime("%d-%m-%y")
    nome_arquivo = f"{nome_base}_{data_hoje}.xlsx"
    os.makedirs(pasta_destino, exist_ok=True)
    caminho_completo = os.path.join(pasta_destino, nome_arquivo)
    df.to_excel(caminho_completo, index=False)
    print(f"Planilha salva em:\n{caminho_completo}")
    return caminho_completo


def main():
    # Localiza o arquivo mais recente da base de controle em data/processed/
    arquivos = [
        f for f in os.listdir(DATA_PROCESSED_DIR)
        if f.startswith("base_de_controle_transferencias_especiais") and f.endswith(".xlsx")
    ]
    if not arquivos:
        raise FileNotFoundError(
            f"Nenhuma base de controle encontrada em {DATA_PROCESSED_DIR}. "
            "Execute primeiro o script R api_transferencias.R."
        )
    arquivo_base = sorted(arquivos)[-1]  # usa o mais recente (ordem alfabética de data)
    caminho_base = os.path.join(DATA_PROCESSED_DIR, arquivo_base)

    print(f"Lendo base: {arquivo_base}")
    consolidada_final = pd.read_excel(caminho_base)
    print(consolidada_final.info())

    # Mapeamento de nomes de UOs
    caminho_uo = os.path.join(DATA_RAW_DIR, "UO.xlsx")
    uo = pd.read_excel(caminho_uo)
    print(uo.info())

    # Substitui nomes de executor pelo nome padronizado
    mapa = dict(zip(uo["Nome_Tes"], uo["Nome"]))
    consolidada_final["nome_executor"] = consolidada_final["nome_executor"].replace(mapa)

    salvar_planilha(
        consolidada_final,
        nome_base="base_de_controle_transferencias_especiais",
        pasta_destino=DATA_PROCESSED_DIR,
    )


if __name__ == "__main__":
    main()
