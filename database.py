import sqlite3
import os
from werkzeug.security import generate_password_hash
from config import Config

def get_db():
    conn = sqlite3.connect(Config.DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(Config.UPLOAD_FOLDER):
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        
    conn = get_db()
    cursor = conn.cursor()

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            name TEXT NOT NULL,
            role TEXT DEFAULT 'farmer',
            language TEXT DEFAULT 'te',
            phone TEXT,
            location TEXT DEFAULT 'Vijayawada',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Fields table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fields (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            field_name TEXT NOT NULL,
            crop_name TEXT NOT NULL,
            variety TEXT NOT NULL,
            field_size_acres REAL NOT NULL,
            growth_stage TEXT NOT NULL,
            sowing_date TEXT NOT NULL,
            location TEXT NOT NULL,
            irrigation TEXT NOT NULL,
            soil_type TEXT NOT NULL,
            season TEXT NOT NULL,
            is_primary INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Field Scans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS field_scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            field_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            image_path TEXT NOT NULL,
            issue_name TEXT NOT NULL,
            disease_probability INTEGER NOT NULL,
            health_score INTEGER NOT NULL,
            ai_confidence INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            diagnosis_json TEXT NOT NULL,
            scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (field_id) REFERENCES fields (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Health History table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS health_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            field_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            recorded_date TEXT NOT NULL,
            FOREIGN KEY (field_id) REFERENCES fields (id)
        )
    ''')

    # Market Prices table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS market_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            crop_name TEXT NOT NULL,
            market_name TEXT NOT NULL,
            distance_km INTEGER NOT NULL,
            price_per_quintal INTEGER NOT NULL,
            trend TEXT NOT NULL,
            is_best INTEGER DEFAULT 0,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Smart Alerts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            field_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            risk_level TEXT NOT NULL,
            confidence INTEGER NOT NULL,
            status TEXT DEFAULT 'active',
            action_plan_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (field_id) REFERENCES fields (id)
        )
    ''')

    # Expert Requests table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expert_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_id INTEGER,
            field_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            farmer_notes TEXT,
            voice_text TEXT,
            status TEXT DEFAULT 'Pending',
            expert_response TEXT,
            expert_name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (scan_id) REFERENCES field_scans (id),
            FOREIGN KEY (field_id) REFERENCES fields (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    seed_demo_data(conn)
    conn.close()

def seed_demo_data(conn):
    cursor = conn.cursor()

    # Seed Farmer "Chandu"
    cursor.execute('SELECT id FROM users WHERE username = ?', ('chandu',))
    farmer = cursor.fetchone()
    if not farmer:
        hashed_pw = generate_password_hash('farmer123')
        cursor.execute('''
            INSERT INTO users (username, password_hash, name, role, language, location)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('chandu', hashed_pw, 'Chandu', 'farmer', 'te', 'Vijayawada'))
        farmer_id = cursor.lastrowid
    else:
        farmer_id = farmer['id']

    # Seed Expert Dr. Ramesh
    cursor.execute('SELECT id FROM users WHERE username = ?', ('expert_ramesh',))
    expert = cursor.fetchone()
    if not expert:
        hashed_pw = generate_password_hash('expert123')
        cursor.execute('''
            INSERT INTO users (username, password_hash, name, role, language, location)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('expert_ramesh', hashed_pw, 'Dr. Ramesh Kumar (Senior Agronomist)', 'expert', 'te', 'Vijayawada KVK'))

    # Seed Primary Field for Chandu
    cursor.execute('SELECT id FROM fields WHERE user_id = ?', (farmer_id,))
    field = cursor.fetchone()
    if not field:
        cursor.execute('''
            INSERT INTO fields (
                user_id, field_name, crop_name, variety, field_size_acres,
                growth_stage, sowing_date, location, irrigation, soil_type, season, is_primary
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            farmer_id, 'East River Bank Field', 'Rice', 'BPT-5204', 2.5,
            'Tillering', '15 July 2026', 'Vijayawada', 'Borewell', 'Clay Loam', 'Kharif', 1
        ))
        field_id = cursor.lastrowid
    else:
        field_id = field['id']

    # Seed Health History
    cursor.execute('SELECT COUNT(*) as count FROM health_history WHERE field_id = ?', (field_id,))
    if cursor.fetchone()['count'] == 0:
        history = [
            (field_id, 82, '07 Aug'),
            (field_id, 74, '09 Aug'),
            (field_id, 61, '11 Aug')
        ]
        cursor.executemany('''
            INSERT INTO health_history (field_id, score, recorded_date) VALUES (?, ?, ?)
        ''', history)

    # Seed Market Prices for Rice
    cursor.execute('SELECT COUNT(*) as count FROM market_prices')
    if cursor.fetchone()['count'] == 0:
        markets = [
            ('Rice', 'Vijayawada', 18, 2450, '+4%', 0),
            ('Rice', 'Guntur', 32, 2380, '-2%', 0),
            ('Rice', 'Tenali', 45, 2520, '+6%', 1),
            ('Rice', 'Mangalagiri', 25, 2410, '0%', 0)
        ]
        cursor.executemany('''
            INSERT INTO market_prices (crop_name, market_name, distance_km, price_per_quintal, trend, is_best)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', markets)

    # Seed Smart Alert
    cursor.execute('SELECT COUNT(*) as count FROM alerts WHERE field_id = ?', (field_id,))
    if cursor.fetchone()['count'] == 0:
        action_plan_json = '''{
            "immediate": [
                "Inspect lower stem and leaves for brown spots or water-soaked lesions.",
                "Ensure proper field drainage to avoid lingering standing water around root zones."
            ],
            "next_48h": [
                "Avoid applying excessive nitrogen fertilizer during this wet period.",
                "Monitor relative leaf moisture in the morning."
            ],
            "next_7d": [
                "Continue daily health scans with AgriGuard AI.",
                "Prepare bio-fungicide preventative measures if cloud cover persists."
            ],
            "why_this_alert": [
                "Heavy rainfall detected (over 45mm recorded in 24 hours)",
                "High atmospheric humidity (78%) creating fungal breeding grounds",
                "Crop is in vulnerable growth stage (Tillering)",
                "Soil moisture levels remain high in Clay Loam soil"
            ]
        }'''
        cursor.execute('''
            INSERT INTO alerts (field_id, title, message, risk_level, confidence, status, action_plan_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            field_id,
            '🚨 SMART FIELD ALERT',
            'Heavy rainfall may increase fungal infection risk.',
            'HIGH',
            87,
            'active',
            action_plan_json
        ))

    conn.commit()

if __name__ == '__main__':
    init_db()
    print("AgriGuard AI Database initialized successfully.")
