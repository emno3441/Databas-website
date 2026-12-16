from contextlib import contextmanager
import os
from collections.abc import Iterator
from pathlib import Path
import getpass
import pymysql
from requests import get
from dotenv import load_dotenv
from pymysql.connections import Connection
from sshtunnel import SSHTunnelForwarder

# loading variables from secure .env file, if no such file exists input manually
if Path(__file__).with_name(".env").exists():
    load_dotenv(Path(__file__).with_name(".env"), override=True)

    ssh_user = os.environ["SSH_USER"]
    ssh_password = os.environ["SSH_PASSWORD"]
    remote_bind_address = (os.environ["HOST"], 3306)

    user=os.environ["DB_USER"]
    password=os.environ["DB_PASSWORD"]
    database=os.environ["DB_USER"]
else:
    print("Error: .env file not found. Please input necessary credentials")
    ssh_user = input("SSH User: ")
    ssh_password = getpass.getpass("SSH Password: ")
    remote_bind_address = (input("Host: "), 3306)
    user = input("DB User: ")
    password = input("DB Password: ")
    database = input("DB Name: ")

# implements mysql connection through ssh tunnel function and using context
@contextmanager
def mysql_connection() -> Iterator[Connection]:
    # uses with statement to automatically close the ssh tunnel after use
    with SSHTunnelForwarder(
        ("fries.it.uu.se", 22),
        ssh_username=ssh_user,
        ssh_password=ssh_password,
        remote_bind_address=remote_bind_address,
        local_bind_address=("127.0.0.1", 0),
    ) as tunnel:
        # uses with statement for same reason as above
        with pymysql.connect(
            host="127.0.0.1",
            user=user,
            password=password,
            port=tunnel.local_bind_port,
            database=database,
        # connection which is handed to the cursor
        ) as connection: 
            yield connection
