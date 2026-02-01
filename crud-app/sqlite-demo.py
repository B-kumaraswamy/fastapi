import sqlite3 

conn = sqlite3.connect('test.db')
cursor = conn.cursor() 

# List all tables in database 
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables in database:", tables) 

if tables:
    table_name = tables[0][0]  # Get the first table name  
    # List all columns in the first table 
    cursor.execute(f'SELECT * FROM {table_name};')
    rows = cursor.fetchall() 
    for row in rows:
        print(row)
        
        
# Close the connection
conn.close()        