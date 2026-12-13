
import sqlite3

# Connect to database
connection = sqlite3.connect("data/atmosync.db")

# Read SQL file
with open("sql/analysis_queries.sql", "r") as file:
    sql_script = file.read()

# Execute SQL queries
cursor = connection.cursor()

for statement in sql_script.split(";"):

    if statement.strip():
        print("\nExecuting Query:")
        print(statement.strip())

        cursor.execute(statement)

        if cursor.description:
            rows = cursor.fetchall()

            for row in rows:
                print(row)

connection.close()

print("\nAll SQL Queries Executed Successfully!")
