# Transport Models

Reusable Python functions for gas transport models, thermodynamics, and numerical models.

This repository contains the reusable scientific functions used by projects such as [`transport-properties-analysis`](https://github.com/SimoneGnaccarini/transport-properties-analysis).

Project-specific experimental data, executable analyses, figures, and fitted results should be stored in the corresponding analysis repository rather than in this package.

## Repository structure

```text
transport-models/
├── src/             # Python package source code
├── tests/           # Automated tests
├── pyproject.toml   # Package metadata, dependencies, and build configuration
├── .gitignore       # Files and folders that Git must not track
├── LICENSE          # Software license
└── README.md        # Installation and usage instructions
```

## Requirements

Install the following programs before continuing:

- **Python 3.10 or later**: <https://www.python.org/downloads/>
- **Git**: <https://git-scm.com/downloads>
- An internet connection for the first installation

Check that Python and Git are installed:

```bash
python --version
git --version
```

On macOS/Linux, if `python` is not recognized, try:

```bash
python3 --version
```

On Windows, if `python` is not recognized, try:

```powershell
py --version
```

## Installation for users

Users who only need the models do not need to clone or modify this repository manually.

### 1. Create a virtual environment

#### macOS/Linux

```bash
mkdir -p transport-models-test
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

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 2. Install the package

Update `pip`:

```bash
python -m pip install --upgrade pip
```

Install the package from GitHub:

```bash
python -m pip install "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master"
```

The `master` branch represents the latest development version and may change over time.

For reproducible research, the analysis repository should install a validated release tag or exact commit rather than the continuously changing `master` branch.

### 3. Verify the installation

Check that the package is installed:

```bash
python -m pip show transport-models
```

Check for broken dependencies:

```bash
python -m pip check
```

The expected result is:

```text
No broken requirements found.
```

## Installing a specific version

For reproducibility, a project can depend on a specific version of
`transport-models` rather than always using the latest development branch.

### Install the latest version from the main branch

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master
```

### Install a specific release

If a release tag is available (recommended):

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v1.0.0
```

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v1.1.0
```

### Install a specific commit

For complete reproducibility, a project can pin an exact commit:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@8c2f3b1
```

where `8c2f3b1` is the commit hash.

### Example requirements.txt

```text
numpy>=1.26
scipy>=1.13

transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v1.0.0
```

The package is installed automatically together with all other dependencies:

```bash
python -m pip install -r requirements.txt
```

## Installation for development

Use this procedure only if you want to inspect, modify, or test the source code.

Clone the repository:

```bash
git clone https://github.com/SimoneGnaccarini/transport-models.git
cd transport-models
```

Create and activate a virtual environment.

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activatewershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the package in editable mode:

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

Editable mode means that changes made to the files under `src/` are immediately available in the active virtual environment without reinstalling the package.

## Running the tests

From the repository root, with the virtual environment active, install `pytest` if it is not already available:

```bash
python -m pip install pytest
```

Run the complete test suite:

```bash
python -m pytest -v
```

A successful test run should end without `failed` or `error` entries.

## Updating an installed development version

If you cloned the repository for development, first check for local modifications:

```bash
git status
```

If Git reports:

```text
nothing to commit, working tree clean
```

download the latest changes:

```bash
git pull --rebase
```

If `pyproject.toml` has changed, update the editable installation:

```bash
python -m pip install --upgrade -e .
python -m pip check
```

If `git status` reports local modifications, commit or save them before pulling.

## Package versions and reproducibility

Installing from `master` retrieves the current state of the main development branch.

For a reproducible analysis, install a release tag:

```bash
python -m pip install "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v0.1.0"
```

Alternatively, install an exact validated commit:

```bash
python -m pip install "transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@COMMIT_HASH"
```

Replace `COMMIT_HASH` with the complete Git commit hash.

## Guidance for contributors

Contributors who only need to run an analysis should normally work in the corresponding analysis repository, such as `transport-properties-analysis`.

They may inspect this repository to understand:

- the scientific equations and assumptions;
- the expected input units;
- the implementation of thermodynamic and transport models;
- the automated tests;
- the package dependencies.

Changes to reusable models should not be made only inside an analysis script. Proposed model changes should be implemented and tested in `transport-models`.

Contributors should preferably create a separate Git branch and submit the changes for review before merging them into `master`.

## Maintenance recommendations

Before publishing a new package version:

1. create a fresh virtual environment;
2. install the package using `python -m pip install .`;
3. run `python -m pip check`;
4. run the complete test suite with `python -m pytest -v`;
5. verify the models against known or validated results;
6. update the package version in `pyproject.toml`;
7. commit the validated changes;
8. create a corresponding Git release tag;
9. update the dependent analysis repositories to use the validated tag.

## License

This project is distributed under the MIT License. See the LICENSE file for the complete license text.

The software is provided without warranty. Users are responsible for verifying that the models, assumptions, equations, units, and numerical results are appropriate for their application.