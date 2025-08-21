import sqlite3

with sqlite3.connect("tasks.db") as con:
    con.execute("PRAGMA foreign_keys = ON;")
    sql = """
    DROP TABLE IF EXISTS tasks;
    DROP TABLE IF EXISTS status;
    DROP TABLE IF EXISTS users;

    CREATE TABLE users (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname  TEXT NOT NULL,
        email     TEXT NOT NULL UNIQUE
    );

    CREATE TABLE status (
        id    INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT NOT NULL UNIQUE
    );

    CREATE TABLE tasks (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        title       TEXT NOT NULL,
        description TEXT,
        status_id   INTEGER NOT NULL,
        user_id     INTEGER NOT NULL,
        FOREIGN KEY (status_id) REFERENCES status(id) ON UPDATE CASCADE,
        FOREIGN KEY (user_id)   REFERENCES users(id)  ON DELETE CASCADE
    );

    INSERT INTO status(name) VALUES ('new'), ('in progress'), ('completed');
    """
    con.executescript(sql)
