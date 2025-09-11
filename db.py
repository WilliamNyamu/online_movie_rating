from getpass import getpass
from mysql.connector import connect, Error

try:
    with connect(
        host = "127.0.0.1",
        port = 3309,
        user = input("Enter username: "),
        password = getpass("Enter password: ")
    ) as connection:
        create_db_query = "CREATE DATABASE IF NOT EXISTS online_movie_rating"
        with connection.cursor() as cursor:
            cursor.execute(create_db_query)
            print("Database 'online_movie_rating' created successfully.")
        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES")
            for db in cursor:
                print(db)
        with connection.cursor() as cursor:
            cursor.execute("DROP DATABASE IF EXISTS movie_db")
            print("'movie_db' successfully deleted")
        
        
except Error as e:
    print("Error occurred while connecting to database:", e)