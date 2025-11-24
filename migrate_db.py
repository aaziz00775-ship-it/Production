import sqlite3

DB_NAME = "fabric_production.db"

def migrate_database():
    """Add group_number and shift columns to existing database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        # Add group_number to employees if it doesn't exist
        cursor.execute("PRAGMA table_info(employees)")
        columns = [col[1] for col in cursor.fetchall()]
        if 'group_number' not in columns:
            cursor.execute("ALTER TABLE employees ADD COLUMN group_number INTEGER DEFAULT 1")
            print("Added group_number column to employees table")
        
        # Add shift to production if it doesn't exist
        cursor.execute("PRAGMA table_info(production)")
        columns = [col[1] for col in cursor.fetchall()]
        if 'shift' not in columns:
            cursor.execute("ALTER TABLE production ADD COLUMN shift INTEGER DEFAULT 1")
            print("Added shift column to production table")
        
        conn.commit()
        print("Migration completed successfully!")
    except Exception as e:
        print(f"Migration error: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
