import pandas as pd

ARQUIVO_CRU = "data/raw/sales.csv"
ARQUIVO_LIMPO = "data/processed/sales_clean.csv"


def limpar():
    df = pd.read_csv(ARQUIVO_CRU)

    # 1. datas: texto vira data de verdade
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # 2. status: tira espaços, deixa minúsculo e tira o acento
    df["status"] = df["status"].str.strip().str.lower()
    df["status"] = df["status"].replace({"concluído": "concluido"})

    # 3. remove linhas totalmente repetidas
    df = df.drop_duplicates()

    # 4. cria a coluna de receita
    df["receita"] = df["quantidade"] * df["preco_unitario"]

    # 5. salva com ; como separador e vírgula como decimal
    df.to_csv(ARQUIVO_LIMPO, sep=";", decimal=",", index=False)
    return df


if __name__ == "__main__":
    resultado = limpar()
    print("Linhas depois da limpeza:", len(resultado))
    print(resultado["status"].value_counts())