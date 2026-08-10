import sqlite3 as db

def main():
  with open("jokes.txt", "r", encoding="utf-8") as f:
    jokes = f.readlines()

  with db.connect("app.db") as connection:
    with connection:
      cursor = connection.cursor()
      cursor.executemany("INSERT INTO jokes (joke) VALUES (?)", [(joke.strip(),) for joke in jokes])

  print("Jokes imported")

if __name__ == "__main__":
    main()