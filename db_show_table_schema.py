"""
USING THE DESCRIBE STATEMENT TO SHOW TABLE SCHEMA
To get some results back from the cursor object, you need to use cursor.fetchall(). 
This method fetches all rows from the last executed statement. Assuming you already have the MySQLConnection object in the connection variable, 
you can print out all the results fetched by cursor.fetchall():
"""
from getpass import getpass
from mysql.connector import connect, Error

try:
    with connect (
        host = "127.0.0.1",
        port = 3309,
        user = input("Enter username: "),
        password = getpass("Enter password: "),
        database = "online_movie_rating"
    ) as connection:
        show_tables_query = "DESCRIBE movies"
        with connection.cursor() as cursor:
            cursor.execute(show_tables_query)
            # Fetch rows from last executed query
            results = cursor.fetchall()
            for row in results:
                print(row)
except Error as e:
    print(e)


"""
Once you execute the above code, you should receive a table 
containing information about all the columns in movies table. 
For each column, you’ll receive details like the column’s data 
type, whether the column is a primary key, and so on.
"""