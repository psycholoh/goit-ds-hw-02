import sqlite3
from faker import Faker
import random

fake = Faker()

with sqlite3.connect("tasks.db") as con:
    users = [(fake.name(), fake.email()) for _ in range(10)]
    con.executemany("INSERT INTO users(fullname, email) VALUES (?, ?)", users)

  
    user_ids = [row[0] for row in con.execute("SELECT id FROM users").fetchall()]

   
    status_ids = [row[0] for row in con.execute("SELECT id FROM status").fetchall()]


    tasks = [
        (
            fake.sentence(nb_words=4),   
            fake.text(),                
            random.choice(status_ids),  
            random.choice(user_ids)    
        )
        for _ in range(20)
    ]
    con.executemany(
        "INSERT INTO tasks(title, description, status_id, user_id) VALUES (?, ?, ?, ?)",
        tasks
    )

print("База заполнена фейковыми данными!")
