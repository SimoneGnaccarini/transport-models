# Transport Models

Reusable Python models for gas solubility, thermodynamics, and membrane-transport calculations.

This repository is a **Python package**. It contains reusable functions and models; project-specific data and executable analyses belong in a separate analysis repository, such as [`solubility-analysis`](https://github.com/SimoneGnaccarini/solubility-analysis).

## Requirements

Before starting, install:

- **Python 3.10 or later**: <https://www.python.org/downloads/>
- **Git**: <https://git-scm.com/downloads>

Check that both programs are available by opening Terminal on macOS/Linux or PowerShell on Windows and running:

```bash
python --version
git --version
```

On macOS or Linux, if `python` is not recognized, try:

```bash
python3 --version
```

## Installation for users

The recommended method is to install the package directly from GitHub inside a virtual environment.

### 1. Create a working folder

Choose a location in which to keep your Python projects. Then open Terminal or PowerShell in that location.

### 2. Create a virtual environment

#### macOS/Linux

```bash
mkdir transport-models-test
cd transport-models-test
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
mkdir transport-models-test
cd transport-models-test
py -m venv .venv
.venv\Scripts\Activate.ps1
```

After activation, `(.venv)` should appear at the beginning of the command line.

If PowerShell blocks activation, run this command once in the same PowerShell window and then try activation again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Update pip

```bash
python -m pip install --upgrade pip
```

### 4. Install Transport Models from GitHub

```bash
python -m pip install "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master"
```

The quotation marks are recommended, especially in PowerShell.

### 5. Check the installation

```bash
python -m pip show transport-models
```

The command should display information including the package name and installed version.

Also run:

```bash
python -c "import transport_models; print('transport-models imported successfully')"
```

If the final message is printed without an error, the package can be imported correctly.

> If the import name defined in `src/` is not `transport_models`, replace it in the command above with the actual package-directory name. The distribution name used by `pip` and the Python import name can differ.

## Installation for development

Use this method if you want to modify the models or run the tests.

```bash
git clone https://github.com/SimoneGnaccarini/transport-models.git
cd transport-models
```

Create and activate a virtual environment as shown above, then install the package in editable mode:

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

Changes made to the source files will then be available without reinstalling the package.

## Run the tests

From the repository root, with the virtual environment active, run:

```bash
python -m pip install pytest
python -m pytest -v
```

A successful run ends with a summary containing `passed` and no `failed` or `error` entries.

## Updating an existing installation

```bash
python -m pip install --upgrade --force-reinstall "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master"
```

For reproducible research, prefer installing a validated release tag or exact commit instead of the moving `master` branch. For example:

```bash
python -m pip install "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@COMMIT_HASH"
```

Replace `COMMIT_HASH` with the exact validated Git commit.

## Uninstalling

```bash
python -m pip uninstall transport-models
```

## Troubleshooting

### `git` is not recognized

Install Git from <https://git-scm.com/downloads>, close Terminal/PowerShell, reopen it, and run:

```bash
git --version
```

### `python` is not recognized on Windows

Try:

```powershell
py --version
```

When installing Python from python.org, enable the option **Add Python to PATH**.

### `No module named ...`

Check that the virtual environment is active and that the package is installed in that environment:

```bash
python -m pip show transport-models
```

### GitHub authentication error

This repository is currently public, so installation should not require a GitHub account. If it is made private, users must first be granted access and authenticate with GitHub.

## Repository structure

```text
transport-models/
├── src/                # package source code
├── tests/              # automated tests
├── pyproject.toml      # package metadata and dependencies
└── README.md           # installation and usage instructions
```

## Maintenance notes

- Do not commit generated files, virtual environments, caches, or macOS metadata.
- Include `.DS_Store`, `.venv/`, `__pycache__/`, `.pytest_cache/`, and build artifacts in `.gitignore`.
- Before publishing a release, run the complete test suite in a newly created virtual environment.
