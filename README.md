# Databas-website

Install the project dependencies:

```sh
pip install -r requirements.txt
```

Set these values in the ignored `.env` file:

```dotenv
SSH_USER=your_ssh_username
SSH_PASSWORD=your_ssh_password
HOST=your_mysql_host_as_seen_from_fries
DB_USER=your_database_username
DB_PASSWORD=your_database_password
```

The script opens an SSH tunnel to `fries.it.uu.se` on port 22, forwards to
`HOST` on MySQL's default port 3306, and lists tables in the `lidy` database:

```sh
python connect.py
```
