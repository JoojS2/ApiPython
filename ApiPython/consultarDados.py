
import mysql.connector
from getpass import getpass

try:
    # Conectar ao banco de dados
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="251206Jlm@",
        database="db_importdados"
    )

    cursor = conn.cursor()

    print("\n=== CONSULTA DE TÍTULOS ===")
    print("1 - Listar todos os títulos")
    print("2 - Consultar por situação")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        sql = "SELECT * FROM tb_titulos"
        cursor.execute(sql)

    elif opcao == "2":
        situacao = input("Digite a situação (Pago, Pendente ou Atrasado): ")

        sql = """
        SELECT * FROM tb_titulos
        WHERE SituacaoTitulo = %s
        """
        cursor.execute(sql, (situacao,))

    else:
        print("Opção inválida!")
        cursor.close()
        conn.close()
        exit()

    resultados = cursor.fetchall()

    print(f"\nTotal de títulos encontrados: {len(resultados)}\n")

    if resultados:
        for titulo in resultados:
            print(titulo)
    else:
        print("Nenhum título encontrado.")

    cursor.close()
    conn.close()

except mysql.connector.Error as erro:
    print(f"Erro ao consultar o MySQL: {erro}")
