
import mysql.connector
import pandas as pd
from getpass import getpass
from pathlib import Path

print("Iniciando exportação...")

# Conectar ao MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Digite sua senha do MySQL: "),
    database="db_importdados"
)

try:
    cursor = conn.cursor()

    # Buscar os dados da tabela
    cursor.execute("SELECT * FROM tb_titulos")

    colunas = [coluna[0] for coluna in cursor.description]
    registros = cursor.fetchall()

    # Criar a planilha Excel
    df = pd.DataFrame(registros, columns=colunas)

    # Salvar na pasta Downloads
    destino = Path.home() / "Downloads" / "titulos.xlsx"
    df.to_excel(destino, index=False)

    print("Planilha criada com sucesso!")
    print(f"Arquivo salvo em: {destino}")

finally:
    cursor.close()
    conn.close()
