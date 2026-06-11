import mysql.connector

con = mysql.connector.connect(
    host='localhost',
    user="root",
    password="Aluno99",
    database="loja"
)

cursor = con.cursor()