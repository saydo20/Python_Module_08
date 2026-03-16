import sys
import os


# Function to check if we are inside a virtual environment
def construct() -> None:
    # If prefix and base_prefix are the same
    # we are NOT in a virtual environment
    if sys.prefix == sys.base_prefix:
        print("\nMATRIX STATUS: You're still plugged in\n")

        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")

        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print()
        print("To enter the construct, run:")
        # Command to create a virtual environment
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env")
        print("Scripts")
        print("activate    # On Windows")
        print("\nThen run this program again")

    # If they are different, we ARE inside a virtual environment
    else:
        print("\nMATRIX STATUS: Welcome to the construct\n")

        # Show the Python executable used by the virtual environment
        print(f"Current Python: {sys.executable}")
        # Get the virtual environment path from environment variables
        venv = os.environ.get("VIRTUAL_ENV")
        # Print the name of the virtual environment
        print(f"Virtual Environment: {venv.split('/')[-1]}")
        print(f"Environment Path: {sys.prefix}")

        print()
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")

        print()
        print("Package installation path:")
        # Loop through Python paths and show where packages will be installed
        for path in sys.path:
            if "site-packages" in path:
                print(path)


if __name__ == "__main__":
    try:
        construct()
    except Exception as e:
        print(f"error :{e}")
