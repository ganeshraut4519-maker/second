import pyodbc
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'DATABASE=project;'
    'SERVER=DESKTOP-JM718LQ\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)

print('connect to database...')
cursor = conn.cursor()
cursor.execute('select * from cust')
data = cursor.fetchall()
for row in data:
    print(row)
cursor.close()
conn.close()