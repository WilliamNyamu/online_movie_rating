from getpass import getpass
from mysql.connector import connect, Error

try:
    with connect(
        host = "127.0.0.1",
        port = 3309,
        user = input("Enter username: "),
        password = getpass("Enter password: "),
        database = "movie_db"
    ) as connection:
        print(repr(connection))
except Error as e:
    print(e)