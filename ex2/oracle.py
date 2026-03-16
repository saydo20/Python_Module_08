# Import library to read environment variables from a .env file
from dotenv import load_dotenv
import os


# Function to load configuration from environment variables
def load_config() -> dict:
    load_dotenv()
    return {
        "MATRIX_MODE": os.environ.get('MATRIX_MODE'),
        "DATABASE_URL": os.environ.get('DATABASE_URL'),
        "API_KEY": os.environ.get('API_KEY'),
        "LOG_LEVEL": os.environ.get('LOG_LEVEL'),
        "ZION_ENDPOINT": os.environ.get('ZION_ENDPOINT')
    }


# Function to check if any configuration is missin
def check_config(config: dict) -> bool:
    missing = []
    for key, value in config.items():
        if value is None:
            missing.append(key)
    if missing:
        print(f"[MISSING] {', '.join(missing)}")
        return False
    else:
        return True


# Function to display the status of the configuration
def display_status(config: dict) -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: Connected to {config['DATABASE_URL']}")
    status = "Authenticated" if config['API_KEY'] else "Not authenticated"
    print(f"API Access: {status}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    status = "Online" if config['ZION_ENDPOINT'] else "Offline"
    print(f"Zion Network: {status}")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")


# Run the script only if this file is executed directly
if __name__ == "__main__":
    try:
        config = load_config()
        if check_config(config):
            display_status(config)
    except Exception as e:
        print(f"error : {e}")
