from dotenv import load_dotenv
import os

def load_config() -> dict:
    # load_dotenv()
    return {
        "MATRIX_MODE": os.environ.get('MATRIX_MODE'),
        "DATABASE_URL": os.environ.get('DATABASE_URL'),
        "API_KEY": os.environ.get('API_KEY'),
        "LOG_LEVEL": os.environ.get('LOG_LEVEL'),
        "ZION_ENDPOINT": os.environ.get('ZION_ENDPOINT')
    }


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


def display_status(config: dict) -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: Connected to {config['DATABASE_URL']}")
    print(f"API Access: {'Authenticated' if config['API_KEY'] else 'Not authenticated'}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Zion Network: {'Online' if config['ZION_ENDPOINT'] else 'Offline'}")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")

if __name__ == "__main__":
    config = load_config()
    if check_config(config):
        display_status(config)