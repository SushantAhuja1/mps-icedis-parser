import mysql.connector
import json

def sync_to_mysql():
    try:
        # 1. Connect to MySQL Server using the Unix Socket (Mac specific)
        db = mysql.connector.connect(
            user="root",
            password="root",
            unix_socket="/tmp/mysql.sock" 
        )
        cursor = db.cursor()

        # 2. Create Database and Table
        cursor.execute("CREATE DATABASE IF NOT EXISTS mps_data")
        cursor.execute("USE mps_data")
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agency_orders (
                id INT AUTO_INCREMENT PRIMARY KEY,
                agency_name VARCHAR(255),
                journal_title VARCHAR(500),
                subscriber_name VARCHAR(255),
                address TEXT,
                ip_ranges TEXT,
                price DECIMAL(10, 2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # 3. Load the AI-generated JSON
        with open('parsed_output.json', 'r') as f:
            data = json.load(f)

        # 4. Extract data from the specific AI structure
        agency = data.get('agency_info', 'Unknown')
        orders = data.get('order_details', [])
        # Join the technical list into one string
        tech_ips = " | ".join(data.get('technical', []))

        insert_query = """
            INSERT INTO agency_orders (agency_name, journal_title, subscriber_name, address, ip_ranges, price)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        # 5. Insert each order found by the AI
        count = 0
        for order in orders:
            values = (
                agency,
                order.get('journal_title'),
                order.get('subscriber_name'),
                order.get('address'),
                tech_ips,
                0.00  # Defaulting price to 0.00 based on your current AI output
            )
            cursor.execute(insert_query, values)
            count += 1

        db.commit()
        print(f"--- SUCCESS! {count} orders are now in your MySQL 'mps_data' database. ---")
        
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")
    except Exception as e:
        print(f"General Error: {e}")
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()

if __name__ == "__main__":
    sync_to_mysql()