import sqlite3

connection = sqlite3.connect("mydatabase.db")
cursor = connection.cursor()

#create table 
cursor.execute ('''Create table if not exists users (id integer Primary Key, Name Varchar(100), Contact_no Bigint, age Integer )''')

# insert values 
cursor.execute("Insert into users (Name, Contact_no, age) values (?, ?, ?)", ("Imran", 7562235645, 18))
cursor.execute("Insert into users (Name, Contact_no, age) values (?, ?, ?)", ("Farhan", 7895564235, 25))

#Delete command
cursor.execute("Delete from users where id = 4")

#update command
cursor.execute("update users set Name = ? where id = ?", ("furqaaan", 1))

#for data changing queires commit is required 
connection.commit()

#select Command
cursor.execute("Select * from users")
print(cursor.fetchall())