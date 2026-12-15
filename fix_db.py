import pymysql

try:
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='astha123',
        database='gyaanshelf'
    )
    cursor = conn.cursor()
    
    # Check if condition column exists
    cursor.execute("DESCRIBE books")
    columns = cursor.fetchall()
    column_names = [col[0] for col in columns]
    
    if 'condition' not in column_names:
        print("Adding missing 'condition' column...")
        cursor.execute("""
            ALTER TABLE books ADD COLUMN condition ENUM('Like New', 'Good', 'Fair', 'Worn') 
            DEFAULT 'Good' AFTER price
        """)
        conn.commit()
        print("✓ Column 'condition' added successfully!")
    else:
        print("✓ Column 'condition' already exists")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"✗ Error: {e}")
