import sys
print("Python script started", file=sys.stderr)

try:
    print("Importing mysql.connector...", file=sys.stderr)
    import mysql.connector
    print("Successfully imported mysql.connector", file=sys.stderr)
    
    print("Testing database connection...", file=sys.stderr)
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='qnas',
        connection_timeout=5
    )
    print("Database connection successful!", file=sys.stderr)
    conn.close()
    
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    import traceback
    traceback.print_exc(file=sys.stderr)
