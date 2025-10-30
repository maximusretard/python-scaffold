# Python bare-bones scaffold

Minimal Python scaffold using `uv` for dependency management and a simple readiness check script.

## Requirements

- Ubuntu (native or WSL)
- Python >= 3.12
- uv (install below)

## Quickstart

```sh
# Verify Python & install if necessary:
python3 --version || sudo apt install python3
python3 -m ensurepip --version || sudo apt install python3-pip
pipx --version || pip install --user pipx

# Install uv per https://docs.astral.sh/uv/getting-started/installation/
# Option 1:
pipx install uv
# Option 2:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Initialize local .env:
cp .env.example .env

# Check readiness & run scripts:
env PYTHONPATH=src uv run python -m app.cli.doctor
env PYTHONPATH=src uv run python -m app.cli.example

# Or, use wrapper shell script (Preferred):
./run app.cli.doctor
./run app.cli.example
```

## Adding dependencies later

```sh
uv add <package>
```

This updates `pyproject.toml`. Then `uv` will resolve and use them automatically.

## Testing

```sh
# Manually
env PYTHONPATH=src uv run python -m unittest -v

# Or, use wrapper shell script (Preferred):
./run-tests
```

Note: unittest discovery looks for files named `test*.py`.

## Project layout

```plaintext
.
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml         # Dependency configuration
├── run                    # Wrapper to run modules via uv
├── run-tests              # Wrapper to run test suite
├── uv.lock                # Locked dependency versions
├── src
│   └── app
│       ├── cli            # Command-line entry points (python -m app.cli.<name>)
│       │   ├── doctor.py  # Readiness check script
│       │   └── example.py # Example CLI script
│       ├── config         # Application configuration (pydantic-settings)
│       │   └── settings.py
│       └── utils          # Utility helpers (e.g., console colors)
│           └── console.py
└── tests                  # Unit tests
    ├── test_settings.py
    └── test_smoke.py
```

You may add new scripts (modules) as `./src/<package>/<sub>/<module>.py`, then run them with `./run <package>.<sub>.<module>`.

## Environment

Define your variables in `.env`. Example:

```sh
APP_NAME=banana
```

Configuration is loaded with `pydantic-settings`. A `.env` file is discovered by searching the current working directory and its parents; OS environment variables take precedence.

Do **NOT** commit the `.env` file to source control. It is gitignored by default.

## IDE Integration

**For WSL + VS Code:**

- Install VS Code in Windows
- Install the [WSL Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) within VS Code
- Open WSL terminal and run `code .` from the root of the project folder
- Run at least one project script (e.g., `./run app.cli.doctor`) to initialize `.venv` folder and install dependencies
- VS Code will automatically detect the new Python virtual environment and prompt to use it
- (Further reading: [https://code.visualstudio.com/docs/remote/wsl](https://code.visualstudio.com/docs/remote/wsl))
