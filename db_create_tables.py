from getpass import getpass
from mysql.connector import connect, Error

try:
    with connect(
        host = "127.0.0.1",
        port = 3309,
        user = input("Enter username: "),
        password = getpass("Enter password: "),
        database = "online_movie_rating",
    ) as connection:
        # Create movies table
        create_movie_table_query = """
        CREATE TABLE IF NOT EXISTS movies (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(100),
            release_year YEAR(4),
            genre VARCHAR(100),
            collection_in_mil INT
        );
        """
        with connection.cursor() as cursor:
            cursor.execute(create_movie_table_query)
            connection.commit() # By Default, MYSQL Connector doesn't autocmmit transactions unless you use the COMMIT command at the end
            print("Movies table created successfully.")
        
        # Create reviewers table
        create_reviewers_table_query ="""
        CREATE TABLE IF NOT EXISTS reviewers (
            id INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(100),
            last_name VARCHAR(100)
        );
        """
        with connection.cursor() as cursor:
            cursor.execute(create_reviewers_table_query)
            connection.commit() # Notice it is connection.commit(), not cursor.commit()
            print("Reviewers table created successfully.")

        # Create ratings table
        create_ratings_table_query = """
        CREATE TABLE IF NOT EXISTS ratings (
            movie_id INT,
            reviewer_id INT,
            rating DECIMAL(2, 1),
            FOREIGN KEY (movie_id) REFERENCES movies(id),
            FOREIGN KEY (reviewer_id) REFERENCES reviewers(id),
            PRIMARY KEY (movie_id, reviewer_id)
        );
        """
        # The PRIMARY KEY (movie_id, reviewer_id) ensures that each reviewer can't rate the same movie more than once.
        with connection.cursor() as cursor:
            cursor.execute(create_ratings_table_query)
            connection.commit()
            print("Ratings table created successfully.")
except Error as e:
    print(e)