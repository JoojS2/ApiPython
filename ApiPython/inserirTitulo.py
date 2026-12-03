
import mysql.connector

def inserir_titulo():
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='251206Jlm@',
           database="db_importdados"
        )

        cursor = conn.cursor()

        descricao = input("Informe a descrição do título......: ")
        data_titulo = input("Digite a data do título (AAAA-MM-DD): ")
        data_venc = input("Data de vencimento (AAAA-MM-DD)....: ")
        id_cliente = int(input("Código do cliente (ID).............: "))
        natureza = input("Natureza do título.................: ")
        valor = float(input("Digite o valor do título...........: "))
        situacao = input("Situação do título.................: ")

        sql = """
    INSERT INTO TB_TITULOS
    (Descricao, DataTitulo, DataVencimento,
     IDCliente, Naturezatitulo, ValorTitulo, SituacaoTitulo)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

        valores = (
            descricao,
            data_titulo,
            data_venc,
            id_cliente,
            natureza,
            valor,
            situacao
        )

        cursor.execute(sql, valores)
        conn.commit()

        print("Título inserido com sucesso!")
        print(f"ID do título: {cursor.lastrowid}")

    except mysql.connector.Error as erro:
        print(f"Erro no banco de dados: {erro}")

    except ValueError:
        print("Erro: informe valores numéricos válidos.")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None and conn.is_connected():
            conn.close()


inserir_titulo()
