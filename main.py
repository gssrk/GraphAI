# from app.api import app
from app.relationships import create_core_relationships, create_advanced_relationships
from app.loader import load_data
from app.db import db

if __name__ == "__main__":
    print("🚀 Starting application...")
    try:
        print("📥 Loading data...")
        load_data()
        print("🔗 Creating core relationships...")
        create_core_relationships()
        print("🔗 Creating advanced relationships...")
        create_advanced_relationships()
    except Exception as e:
        print("❌ Error:", e)
    finally:
        db.close()
        print("🔌 Connection closed")