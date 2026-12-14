import pyodbc
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'DATABASE=project;'
    'SERVER=DESKTOP-JM718LQ\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)

print('Connected to database...')
print('connect')