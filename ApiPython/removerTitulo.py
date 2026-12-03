
import mysql.connector


def remover_titulo_quitado():
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='251206Jlm@',
            database='db_importdados'
        )

        cursor = conn.cursor()

        id_titulo = int(input("Informe o ID do título que deseja remover: "))
        situacao_exigida = "QUITADO"

        sql = """
            DELETE FROM TB_TITULOS
            WHERE IDTitulo = %s AND SituacaoTitulo = %s
        """

        cursor.execute(sql, (id_titulo, situacao_exigida))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"\nTítulo ID {id_titulo} removido com sucesso!")
        else:
            print(
                f"\nNenhum título foi removido. "
                f"Verifique se o ID {id_titulo} existe "
                f"e se a situação está como 'QUITADO'."
            )

    except mysql.connector.Error as err:
        print(f"\nErro no Banco de Dados: {err}")

    except ValueError:
        print("\nErro: Certifique-se de digitar um número válido para o ID.")

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    remover_titulo_quitado()
