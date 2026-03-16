import sys

# Try importing required libraries
# If they are not installed, ignore the error for now
try:
    import pandas
    import numpy
    import matplotlib.pyplot as plt
except ImportError:
    pass


# Function to check if required libraries are installed
def check_dependencies() -> None:
    print("\nLOADING STATUS: Loading programs...\n")

    missing = []
    print("Checking dependencies:")

    # Check pandas
    try:
        import pandas
        print(f"[OK] {pandas.__name__}"
              f" ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        missing.append("pandas")

    # Check numpy
    try:
        import numpy
        print(f"[OK] {numpy.__name__}"
              f" ({numpy.__version__}) -  Network access ready")
    except ImportError:
        missing.append("numpy")

    # Check matplotlib
    try:
        import matplotlib
        print(f"[OK] {matplotlib.__name__}"
              f" ({matplotlib.__version__}) - Visualization ready")
    except ImportError:
        missing.append("matplotlib")

    # If some libraries are missing, show how to install them
    if missing:
        print(f"dependencies missing :{missing}")
        print("for install dependencies")
        print("pip install ", end="")
        print(*missing, sep=" ")
        sys.exit(1)


def show_comparison() -> None:
    print("\nDependency Management Comparison:")
    print("----------------------------------")
    print("pip    : Built-in package manager,"
          " installs from PyPI into current environment")
    print("         Uses requirements.txt, no lock file,"
          " manual venv management")
    print("")
    print("Poetry : Modern dependency manager,"
          " solves pip's weaknesses")
    print("         Uses pyproject.toml +"
          " poetry.lock for fully reproducible environments")
    print("         Creates and manages virtual"
          " environments automatically")
    print("----------------------------------")


# Run dependency check if this file is executed directly
if __name__ == "__main__":
    check_dependencies()


# Function to generate random data (simulation)
def generate_matrix_data() -> tuple[list, list]:
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")

    # Create time values from 0 to 49
    time = numpy.arange(50)

    # Create random signal values
    signal = numpy.random.normal(0, 10, 50)

    return time, signal


# Function to convert data into a pandas DataFrame
def analyze_data(
        time: numpy.ndarray, signal: numpy.ndarray
        ) -> pandas.DataFrame:
    data_frame = pandas.DataFrame({'time': time, 'signal': signal})
    return data_frame


# Function to visualize the data using matplotlib
def visualize_data(data_frame: pandas.DataFrame) -> None:
    plt.plot(data_frame['time'], data_frame['signal'])
    plt.savefig('matrix_analysis.png')
    plt.close()


if __name__ == "__main__":
    try:
        time, signal = generate_matrix_data()
        data_frame = analyze_data(time, signal)
        visualize_data(data_frame)
        show_comparison()
    except Exception as e:
        print(f"error : {e}")
