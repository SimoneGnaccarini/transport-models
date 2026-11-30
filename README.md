# Transport Models

Python package containing reusable mathematical models and utility
functions for gas solubility, thermodynamics, and membrane transport
calculations.

The package is designed to be installed directly from GitHub and imported
into separate analysis projects.

---

## Requirements

The package requires:

- Python 3.10 or later
- Git
- pip

The required Python dependencies, including NumPy and SciPy, are installed
automatically by pip.

Python 3.12 is recommended for the most reliable compatibility with the
scientific Python ecosystem.

---

## Package structure

```text
transport-models/
├── pyproject.toml
├── README.md
├── src/
│   └── transport_models/
│       ├── __init__.py
│       ├── solubility_model.py
│       └── other_model_files.py
└── tests/
    └── test_imports.py
```

The name of the installable project is:

```text
transport-models
```

The name used in Python imports is:

```text
transport_models
```

The hyphen is used by pip, whereas the underscore is used inside Python.

---

# Installation

## 1. Check Python

Open a terminal and check that Python is installed.

### Windows PowerShell

```powershell
py --version
```

### macOS or Linux

```bash
python3 --version
```

Python 3.10 or later is required. Python 3.12 is recommended.

---

## 2. Create a virtual environment

Using a virtual environment is strongly recommended because it keeps the
package and its dependencies isolated from other Python projects.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If Python 3.12 is not available but another compatible Python version is
installed, use:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, the terminal prompt should begin with:

```text
(.venv)
```

---

## 3. Upgrade pip

With the virtual environment active, run:

```bash
python -m pip install --upgrade pip
```

---

## 4. Install a specific package version from GitHub

To install the validated version `v0.1.0`, run:

```bash
python -m pip install "transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.0"
```

This command:

1. downloads the source code from GitHub;
2. selects version `v0.1.0`;
3. builds the Python package;
4. installs `transport-models`;
5. automatically installs its required dependencies.

Using a specific version is recommended because it guarantees that
different users run the same model implementation.

---

## 5. Verify the installation

Run:

```bash
python -c "import transport_models; print(transport_models.__version__)"
```

Expected output:

```text
0.1.0
```

To verify that the solubility module can be imported:

```bash
python -c "import transport_models.solubility_model; print('Import successful')"
```

Expected output:

```text
Import successful
```

You can also inspect the installed package:

```bash
python -m pip show transport-models
```

---

# Basic usage

After installation, the package can be imported from any Python script
running inside the same virtual environment.

## Import the complete solubility module

```python
import transport_models.solubility_model as sol_models
```

The functions can then be called using the module name:

```python
concentration = sol_models.Park_model(
    k_h,
    C_prime,
    b,
    K_agg,
    n,
    pressure,
)
```

Another example:

```python
error = sol_models.NRMSE(
    experimental_values,
    predicted_values,
    number_of_points,
)
```

---

## Import individual functions

Functions can also be imported directly:

```python
from transport_models.solubility_model import Park_model
from transport_models.solubility_model import NRMSE
```

They can then be called without the module prefix:

```python
concentration = Park_model(
    k_h,
    C_prime,
    b,
    K_agg,
    n,
    pressure,
)
```

---

# Installation inside another project

If another repository depends on `transport-models`, add the following
line to its `requirements.txt` file:

```text
transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.0
```

Then install all project dependencies with:

```bash
python -m pip install -r requirements.txt
```

There is no need to clone the `transport-models` repository separately.
pip downloads and installs the specified package version automatically.

---

# Updating the package

Package updates are distributed using Git tags.

For example:

```text
v0.1.0
v0.1.1
v0.2.0
```

A typical versioning scheme is:

- `v0.1.0`: first usable version;
- `v0.1.1`: bug fix that does not change the public interface;
- `v0.2.0`: new functionality or a significant model update;
- `v1.0.0`: first stable and validated release.

To update from version `v0.1.0` to `v0.1.1`, run:

```bash
python -m pip install --upgrade "transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.1"
```

If the package is listed in another project's `requirements.txt`, change:

```text
transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.0
```

to:

```text
transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.1
```

Then run:

```bash
python -m pip install --upgrade -r requirements.txt
```

---

# Development installation

This section is intended for users who need to modify the models.

## 1. Clone the repository

```bash
git clone https://github.com/TUO-USERNAME-GITHUB/transport-models.git
cd transport-models
```

## 2. Create a virtual environment

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install in editable mode

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

The `-e` option means editable installation.

Changes made to files inside:

```text
src/transport_models/
```

are immediately available to Python without reinstalling the package after
every modification.

---

# Running the tests

Install pytest:

```bash
python -m pip install pytest
```

Run the test suite from the repository root:

```bash
pytest -v
```

A successful result should look similar to:

```text
tests/test_imports.py::test_package_import PASSED
```

To run only the import test:

```bash
pytest tests/test_imports.py -v
```

---

# Troubleshooting

## `ModuleNotFoundError: No module named 'transport_models'`

Make sure that the virtual environment is active.

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
source .venv/bin/activate
```

Then reinstall the package:

```bash
python -m pip install --force-reinstall "transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.0"
```

---

## `git` is not recognized

Git must be installed before pip can install the package directly from
GitHub.

### Windows

Install Git with:

```powershell
winget install --id Git.Git -e
```

Close and reopen the terminal, then check:

```powershell
git --version
```

### macOS

Check Git with:

```bash
git --version
```

If macOS asks to install the Command Line Tools, accept the installation.

Alternatively:

```bash
xcode-select --install
```

---

## PowerShell does not activate the virtual environment

If PowerShell reports that script execution is disabled, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Close and reopen PowerShell, then activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

---

## Check which Python interpreter is being used

### Windows

```powershell
where.exe python
```

### macOS or Linux

```bash
which python
```

The returned path should contain `.venv`.

---

## Check the installed version

```bash
python -c "import transport_models; print(transport_models.__version__)"
```

---

## Reinstall the package

```bash
python -m pip uninstall transport-models
python -m pip install "transport-models @ git+https://github.com/TUO-USERNAME-GITHUB/transport-models.git@v0.1.0"
```

---

# Deactivate the environment

When finished, deactivate the virtual environment with:

```bash
deactivate
```

---

# Author

Simone Gnaccarini

PhD research code for gas solubility, thermodynamics, and membrane
transport calculations.