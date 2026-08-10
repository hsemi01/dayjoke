# Class for database operations

import sqlite3 as db
from contextlib import closing
from datetime import datetime
# from random import randint

from pathlib import Path

class Database:
  def __init__(self) -> None:
    # main directory
    main_dir = Path(__file__).parent
    # create db dir if not exists
    db_path = main_dir/"db"
    db_path.mkdir(exist_ok=True)
    self.db_file = db_path/"app.db"
    self.db_jokes_table = "jokes"
    self.db_error_log_file = db_path/"db_errors.log"
    # create tables if not exist
    self.execute({
      "query": f"""
        CREATE TABLE IF NOT EXISTS {self.db_jokes_table} (
          "id" INTEGER PRIMARY KEY,
          "joke" TEXT
        )""",
      "many": False,
      "data": ()
    })
  
  def execute(self, params: dict) -> None:
    """
    Executes a database query with parameters.

    Parameters:
    params (dict): dictionary with query, many and data keys.
    "query" (str): SQL query to execute
    "many" (bool): True if query is meant to be executed with executemany
    "data" (list of tuples or tuple): parameters to pass to the query
    
    Raises:
    db.Error: if a database error occurs
    """
    try:
      with closing(db.connect(self.db_file)) as connection:
        with connection:
          cursor = connection.cursor()
          if params["many"]:
            cursor.executemany(params["query"], params["data"])
          else:
            cursor.execute(params["query"], params["data"])
    except db.Error as e:
      self.addDbLogEntry(e)

  def getRandomJoke(self) -> str:
    """
    Selects random joke from database.
    
    Returns:
    str: text of joke
    """
    try:
      with closing(db.connect(self.db_file)) as connection:
        with connection:
          cursor = connection.cursor()
          jokes_count = cursor.execute(f"SELECT COUNT(*) FROM {self.db_jokes_table}").fetchone()[0]
          if jokes_count == 0:
            return "No jokes in database"
          else:
            joke_id = cursor.execute(f"SELECT id FROM {self.db_jokes_table} ORDER BY RANDOM() LIMIT 1").fetchone()[0]
            return cursor.execute(f"SELECT joke FROM {self.db_jokes_table} WHERE id = ?", (joke_id,)).fetchone()[0]
    except db.Error as e:
      self.addDbLogEntry(e)
      return "Database error"

  def addDbLogEntry(self, e: str) -> None:
    """
    Adds database error to log file.
    
    Parameters:
    e (str): error message
    """
    with open(self.db_error_log_file, "a") as f:
      f.write(f"{datetime.now():%d.%m.%Y %H:%M:%S} - {e}\n")
    print(f"Database error: {e}")
