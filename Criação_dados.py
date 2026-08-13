import sqlite3
import random

conexão = sqlite3.connect("banco.db")
curso = conexão.cursor()

curso.execute("""CREATE TABLE IF NOT EXISTS conta_bancarias(
id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
titular TEXT NOT NULL,
saldo FLOAT NOT NULL,
cpf TEXT NOT NULL UNIQUE 
)""")   

nomes = [
    "João", "Pedro", "Lucas", "Gabriel", "Rafael",
    "Miguel", "Arthur", "Davi", "Bernardo", "Heitor",
    "Enzo", "Theo", "Samuel", "Lorenzo", "Gustavo",
    "Henrique", "Matheus", "Nicolas", "Felipe", "Murilo",
    "Leonardo", "Daniel", "Eduardo", "Guilherme", "Caio",
    "Vitor", "Bruno", "André", "Vinicius", "Diego",
    "Rodrigo", "Marcelo", "Thiago", "Fernando", "Renato",
    "Carlos", "Ricardo", "Alexandre", "Luiz", "José",
    "Antônio", "Francisco", "Roberto", "Paulo", "Marcos",
    "Jorge", "Fábio", "Márcio", "William", "Wesley",
    "Alice", "Sophia", "Helena", "Valentina", "Laura",
    "Manuela", "Isabella", "Julia", "Heloisa", "Luiza",
    "Maria", "Cecilia", "Eloá", "Lorena", "Beatriz",
    "Clara", "Mariana", "Gabriela", "Rafaela", "Giovanna",
    "Amanda", "Larissa", "Leticia", "Camila", "Bianca",
    "Ana", "Carolina", "Vitória", "Yasmin", "Isabela",
    "Eduarda", "Fernanda", "Daniela", "Bruna", "Juliana",
    "Marina", "Natalia", "Patricia", "Renata", "Aline",
    "Vanessa", "Priscila", "Tatiane", "Jessica", "Sabrina",
    "Nicole", "Melissa", "Emily", "Maya", "Chloe"
]

nome = random.choice(nomes)
saldo = random.randint(100,1000)
cpf = ""
for x in range (9):
    cpf = str(random.randint(0,9))

curso.execute("""INSERT INTO conta_bancarias
(titular,saldo,cpf) VALUES
(?,?,?)""",(nome,saldo,cpf))
cpf = ""

conexão.commit()