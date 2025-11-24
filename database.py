import sqlite3
import os
from typing import List, Tuple, Optional

DB_NAME = "fabric_production.db"

class Database:
    def __init__(self, db_name: str = DB_NAME):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
        self.initialize_machines()

    def connect(self):
        """Establish connection to the SQLite database."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
            self.conn.execute("PRAGMA foreign_keys = 1")
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")

    def create_tables(self):
        """Create necessary tables if they don't exist."""
        try:
            # Employees Table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    code TEXT UNIQUE,
                    group_number INTEGER DEFAULT 1
                )
            """)

            # Fabrics Table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS fabrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    code TEXT UNIQUE
                )
            """)

            # Machines Table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS machines (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    number INTEGER UNIQUE NOT NULL,
                    model TEXT
                )
            """)

            # Production Table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS production (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    shift INTEGER NOT NULL DEFAULT 1,
                    machine_id INTEGER NOT NULL,
                    employee_id INTEGER,
                    fabric_id INTEGER,
                    meters REAL DEFAULT 0,
                    FOREIGN KEY (machine_id) REFERENCES machines (id),
                    FOREIGN KEY (employee_id) REFERENCES employees (id),
                    FOREIGN KEY (fabric_id) REFERENCES fabrics (id)
                )
            """)
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"Error creating tables: {e}")

    def initialize_machines(self):
        """Pre-populate the database with 97 machines if not present."""
        try:
            self.cursor.execute("SELECT COUNT(*) FROM machines")
            count = self.cursor.fetchone()[0]
            if count == 0:
                machines = [(i, f"Machine {i}") for i in range(1, 98)]
                self.cursor.executemany("INSERT INTO machines (number, model) VALUES (?, ?)", machines)
                self.conn.commit()
                print("Initialized 97 machines.")
        except sqlite3.Error as e:
            print(f"Error initializing machines: {e}")

    def close(self):
        if self.conn:
            self.conn.close()

if __name__ == "__main__":
    db = Database()
    print("Database initialized successfully.")
    db.close()
