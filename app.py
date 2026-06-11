import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()
DB_USER= os.getenv("DB_USER")
DB_PASSWORD= os.getenv("DB_PASSWORD")
DB_HOST= os.getenv("DB_HOST")
DB_DATABASE= os.getenv("DB_DATABASE")

print(DB_USER)


con = mysql.connector.connect(
     host=DB_HOST,
     user=DB_USER,
     password=DB_PASSWORD,
     database=DB_DATABASE
 )

# cursor = con.cursor()