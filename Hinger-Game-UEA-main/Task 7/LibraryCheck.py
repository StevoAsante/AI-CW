"""

This script checks for the availability of certain Python libraries and 
prints whether they are installed or not.

"""


python3 - <<'PY'
import importlib.util

# Check the libraries available before choosing our implementation.
libraries = ["numpy", "matplotlib", "sklearn", "pandas"]

for library in libraries:
    available = importlib.util.find_spec(library) is not None
    print(f"{library}: {'Available' if available else 'Not installed'}")
PY