
import mysql.connector


def inserir_titulo():
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            database="db_importadados"
        )

        cursor = conn.cursor()

        descricao = input("Descrição do título: ")
        data_titulo = input("Data do título (AAAA-MM-DD): ")
        data_venc = input("Data de vencimento (AAAA-MM-DD): ")
        id_cliente = int(input("Código do cliente: "))
        natureza = input("Natureza do título: ")
        valor = float(input("Valor do título: "))
        situacao = input("Situação do título: ")

        sql = """
        INSERT INTO TB_TITULOS
        (
            Descricao,
            DataTitulo,
            DataVencimento,
            IDCliente,
            Naturezatitulo,
            ValorTitulo,
            SituacaoTitulo
        )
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

        print("\nTítulo inserido com sucesso!")

    except mysql.connector.Error as erro:
        print(f"\nErro no banco de dados: {erro}")

    except ValueError:
        print("\nErro: digite números válidos para ID e valor.")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    inserir_titulo()
