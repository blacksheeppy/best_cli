import sys
import os
from dotenv import load_dotenv

def main():
    print(sys.executable)
    load_dotenv()  # Load environment variables from .env file
    api_key = os.getenv('API_KEY', 'default_key')
    debug_mode = os.getenv('DEBUG', 'False') == 'True'
    dtabase_url = os.getenv('DATABASE_URL', 'sqlite:///:memory:')
    print(f"API Key: {api_key}")
    print(f"Debug Mode: {debug_mode}")
    print(f"Database URL: {dtabase_url}")


if __name__ == "__main__":
    main()
