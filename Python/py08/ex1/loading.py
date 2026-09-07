import sys
from importlib.metadata import version, PackageNotFoundError
from importlib import import_module


def check_dependencies() -> dict[str, dict]:
    """Check dependencies and get version info."""
    dependencies = {}
    required = ["pandas", "numpy", "matplotlib", "requests"]

    for lib in required:
        try:
            import_module(lib)
            v = version(lib)
            dependencies[lib] = {"available": True, "version": v}
        except (ImportError, PackageNotFoundError) as error:
            dependencies[lib] = {"available": False, "version": "N/A"}
            print(f"Error: {error}")

    return dependencies


def show_package_info(deps: dict[str, dict[str, str]]) -> None:
    """Display package versions with descriptions."""
    descriptions = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready"
    }

    for pkg, info in deps.items():
        status = "[OK]" if info["available"] else "[BAD]"
        desc = descriptions.get(pkg, "")
        print(f"{status} {pkg} ({info['version']}) - {desc}")


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    deps = check_dependencies()
    show_package_info(deps)

    if not all(info["available"] for info in deps.values()):
        print("\nERROR: Missing required dependencies!")
        print("Install with: pip install -r requirements.txt")
        sys.exit(1)

    import numpy
    import pandas
    import matplotlib.pyplot as plt

    print("\n" + "="*50)
    print("GENERATING MATRIX DATA")
    print("="*50 + "\n")

    data = numpy.random.rand(1000, 5)

    print("Analyzing Matrix data...")
    df = pandas.DataFrame(data, columns=['A', 'B', 'C', 'D', 'E'])

    print("Processing 1000 data points...")
    print(df.describe())

    print("\nGenerating visualization")
    plt.figure(figsize=(10, 6))
    plt.plot(df.index, df['A'], label='Series A')
    plt.plot(df.index, df['B'], label='Series B')
    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.title('Matrix Data Visualization')
    plt.legend()
    plt.savefig('matrix_plot.png')
    print("\nAnalysis Complete!\nPlot saved as 'matrix_plot.png'")


if __name__ == "__main__":
    main()
