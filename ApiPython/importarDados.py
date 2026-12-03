
import pandas as pd
import mysql.connector
from getpass import getpass
from pathlib import Path

print("=== IMPORTAÇÃO DE TÍTULOS ===")

arquivo = Path(__file__).parent / "titulos.xlsx"

try:
    # Ler a planilha
    df = pd.read_excel(arquivo)

    # Padronizar os nomes das colunas
    df.columns = df.columns.str.strip().str.lower()

    colunas = [
        "idtitulo",
        "descricao",
        "datatitulo",
        "datavencimento",
        "idcliente",
        "naturezatitulo",
        "valortitulo",
        "situacaotitulo"
    ]

    # Verificar as colunas obrigatórias
    faltando = [c for c in colunas if c not in df.columns]

    if faltando:
        raise ValueError(f"Colunas ausentes: {faltando}")

    # Converter datas
    for coluna in ["datatitulo", "datavencimento"]:
        df[coluna] = pd.to_datetime(
            df[coluna], errors="raise"
        ).dt.date

    # Verificar valores vazios
    if df[colunas].isnull().any().any():
        raise ValueError("A planilha contém campos vazios.")

    # Conectar ao MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Digite sua senha do MySQL: "),
        database="db_importdados"
    )

    cursor = conn.cursor()

    sql = """
    INSERT INTO tb_titulos
    (IDTitulo, Descricao, DataTitulo, DataVencimento,
     IDCliente, Naturezatitulo, ValorTitulo, SituacaoTitulo)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    try:
        # Importar registros
        for _, row in df.iterrows():
            valores = (
                int(row["idtitulo"]),
                str(row["descricao"]),
                row["datatitulo"],
                row["datavencimento"],
                int(row["idcliente"]),
                str(row["naturezatitulo"]),
                float(row["valortitulo"]),
                str(row["situacaotitulo"])
            )

            cursor.execute(sql, valores)

        conn.commit()

        print("\nImportação concluída!")
        print(f"Registros importados: {len(df)}")

    except mysql.connector.Error as erro:
        conn.rollback()
        print(f"Erro ao inserir registros: {erro}")

    finally:
        cursor.close()
        conn.close()

except Exception as erro:
    print(f"Erro na importação: {erro}")
