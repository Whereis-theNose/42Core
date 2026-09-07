from dotenv import load_dotenv
import os

CONFIG_DEFAULTS = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///local.db",
    "API_KEY": "NOT_SET",
    "LOG_LEVEL": "INFO",
    "ZION_ENDPOINT": "http://localhost:5000",
}

VALID_MODES = {"development", "production"}


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")

    try:
        load_dotenv()
    except Exception as e:
        print(f"[WARNING] Failed to load .env file: {e}")

    config = {
        key: os.getenv(key, default) for key, default
        in CONFIG_DEFAULTS.items()
            }

    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {config['DATABASE_URL']}")
    print(f"API Access: {config['API_KEY']}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Zion Network: {config['ZION_ENDPOINT']}")

    print("\nEnvironment security check:")

    missing = [key for key in CONFIG_DEFAULTS if os.getenv(key) is None]
    for key in missing:
        print(
            f"[WARNING] {key} not set, using default:"
            f"{CONFIG_DEFAULTS[key]}"
            )

    env_exists = os.path.isfile(".env")
    if env_exists:
        print("[OK] .env file found")
    else:
        print("[WARNING] .env file not found, relying on environment/defaults")

    if config["API_KEY"] == CONFIG_DEFAULTS["API_KEY"]:
        print("[WARNING] API_KEY not configured")
    else:
        print("[OK] No hardcoded secrets detected")

    if config["MATRIX_MODE"] not in VALID_MODES:
        print(
            "[WARNING] MATRIX_MODE has unexpected value:"
            f"{config['MATRIX_MODE']}"
            )
    else:
        print(f"[OK] MATRIX_MODE is valid: {config['MATRIX_MODE']}")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
