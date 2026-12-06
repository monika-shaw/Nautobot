
import psycopg

# Connect to PostgreSQL
connection = psycopg.connect(
    host="postgres-learning",
    port=5432,
    dbname="network_db",
    user="postgres",
    password="postgres123"
)

print("Connected to PostgreSQL successfully!")

# Create cursor
cursor = connection.cursor()

# Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        ip_address VARCHAR(50)
    )
""")

# Insert data
cursor.execute(
    "INSERT INTO devices (name, ip_address) VALUES (%s, %s)",
    ("Router-1", "192.168.1.1")
)

# Save changes
connection.commit()

# Fetch data
cursor.execute("SELECT * FROM devices")

devices = cursor.fetchall()

for device in devices:
    print(device)

# Close connection
cursor.close()
connection.close()
