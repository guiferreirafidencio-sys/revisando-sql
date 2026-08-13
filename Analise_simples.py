import sqlite3
import random
conexão = sqlite3.connect("banco.db")
curso = conexão.cursor()



curso.execute("SELECT COUNT(*) FROM conta_bancarias WHERE saldo >= 500")
contas = curso.fetchall()[0][0]
print(f"existe {contas} usuarios que possuem saldo maior ou igual  que 500 ")