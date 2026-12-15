import os
from pathlib import Path
import pymysql
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"), override=True)

mydb = pymysql.connect(
    host=os.environ["HOST"],
    user=os.environ["USER"],
    password=os.environ["PWD"],
)

mycursor = mydb.cursor()

mycursor.execute("SHOW DATABASES")

for x in mycursor:
    print(x)

mydb.close()