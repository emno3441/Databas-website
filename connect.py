import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv
from sshtunnel import SSHTunnelForwarder

if(not load_dotenv(Path(__file__).with_name(".env"), override=True)): #loading the hidden .env variables stored locally and if fails then ask for input
    print("Could not load .env file. Input detalis manually")
    ssh_user = input("SSH username: ")
    ssh_password = input("SSH password: ")
    host = input("Host: ")
    db_user = input("Database username: ")
    db_password = input("Database password: ")

with SSHTunnelForwarder( #using with statement inorder to autoclose when done and handle errors
    ("fries.it.uu.se", 22),
    ssh_username=os.environ["SSH_USER"],
    ssh_password=os.environ["SSH_PASSWORD"],
    remote_bind_address=(os.environ["HOST"], 3306),
    local_bind_address=("127.0.0.1", 0),
) as tunnel:
    with pymysql.connect( #same as previously
        host="127.0.0.1",
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=tunnel.local_bind_port,
        database=os.environ["DB_USER"]
    ) as mydb:      #the meat of the SQL querries, all previous code is just for connecting to the database
        with mydb.cursor() as mycursor:
            mycursor.execute("SHOW TABLES")
            for row in mycursor:
                print(row)
