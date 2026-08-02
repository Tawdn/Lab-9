"""
Description:
 Creates the people table in the Social Network database
 and populates it with 200 fake people.

Usage:
 python create_db.py
"""
import os
import random
import sqlite3
from datetime import datetime

from faker import Faker

# Determine the path of the database
script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, 'social_network.db')

def main():
    create_people_table()
    populate_people_table()

def create_people_table():
    """Creates the people table in the database"""
    # Open a connection to the database.
    con = sqlite3.connect(db_path)

    # Get a Cursor object that can be used to run SQL queries on the database.
    cur = con.cursor()

    # Define an SQL query that creates a table named 'people'.
    # Each row in this table will hold information about a specific person.
    create_ppl_tbl_query = """
        CREATE TABLE IF NOT EXISTS people
        (
            id         INTEGER PRIMARY KEY,
            name       TEXT NOT NULL,
            email      TEXT NOT NULL,
            address    TEXT NOT NULL,
            city       TEXT NOT NULL,
            province   TEXT NOT NULL,
            bio        TEXT,
            age        INTEGER,
            created_at DATETIME NOT NULL,
            updated_at DATETIME NOT NULL
        );
    """

    # Execute the SQL query to create the 'people' table.
    cur.execute(create_ppl_tbl_query)

    # Commit (save) pending transactions to the database.
    con.commit()

    # Close the database connection.
    con.close()

def populate_people_table():
    """Populates the people table with 200 fake people"""
    # Open a connection to the database.
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    # Create a faker object for English Canadian locale.
    fake = Faker("en_CA")

    # Define an SQL query that inserts a row of data in the people table.
    add_person_query = """
        INSERT INTO people
        (
            name,
            email,
            address,
            city,
            province,
            bio,
            age,
            created_at,
            updated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
    """

    # Generate and insert 200 fake people.
    for _ in range(200):
        now = datetime.now()
        new_person = (
            fake.name(),
            fake.email(),
            fake.street_address(),
            fake.city(),
            fake.administrative_unit(),
            fake.text(max_nb_chars=200),
            random.randint(1, 100),
            now,
            now
        )
        cur.execute(add_person_query, new_person)

    # Commit (save) pending transactions to the database.
    con.commit()

    # Close the database connection.
    con.close()

if __name__ == '__main__':
   main()