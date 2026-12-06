import psycopg

connection = psycopg.connect(
    host="postgres-learning",
    port=5432,
    dbname="network_learning",
    user="monika",
    password="monika123"
)

cursor = connection.cursor()

cursor.execute("SELECT * FROM devices")

devices = cursor.fetchall()

for device in devices:
    print(device)

cursor.close()
connection.close()