import mysql.connector
from typing import List, Dict

def insert_to_database( events: List, password: str, host: str = "localhost", user: str = "root",  database: str = "visitrhodeisland"):
    """
    Connects to the database and inserts event information.

    Args:
        events (list): List of events scraped from visitrhodeisland.com.
        password (str): Password. 
        host (str): Host ip address of the server. Default is localhost.
        user (str): Username. Default is root.
        database (str): Name of the database. Default is visitrhodeisland.

    """
    visitrhodeisland = mysql.connector.connect(host=host,
                               user=user,
                               password=password,
                               database=database)
    cursor = visitrhodeisland.cursor()

    sql = "INSERT INTO events VALUES (DEFAULT, %s, %s, %s, %s, %s, %s, %s)"
    
    

    for row in events:
        val = (
        row['source'], 
        row['title'], 
        row['start_date'], 
        row['end_date'], 
        row['city'], 
        row['admission'], 
        row['link']
        )
        cursor.execute(sql, val)

    visitrhodeisland.commit()