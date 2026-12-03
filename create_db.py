import sqlite3
#create (or open) the database
conn = sqlite3.connect("career_compass.db")

# create a cursor
cursor = conn.cursor()

# create a table 
cursor.execute(""" 
CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
email TEXT UNIQUE
)
""")
# Save changes
conn.commit()

#CLose connection
conn.close()

print("Database created successfully!")

