# AI Agent: Coding Assistant

## Description
This project is a CLI-based, AI-driven coding agent. Think of it as a toy version of Claude Code, powered by Google's Gemini API!

The agent can autonomously process coding tasks by looping through a set of predefined tools until the requested task is complete (or it fails miserably). Its core capabilities allow it to:
* **Scan** files in a directory
* **Read** file contents
* **Overwrite** file contents
* **Execute** the Python interpreter on a file

Whether you give it a straightforward task or a desperate plea like *"my calculator app isn't working and the fate of the universe depends on it working before 11:59 PM"*, the agent will iteratively read, edit, run, and evaluate feedback until the job is done.

---

## Prerequisites
Before setting up the project, ensure your system meets the following requirements:
* **Python 3.10+**
* **The `uv` package manager**
* **Access to a Unix-like shell** (e.g., `bash`, `zsh`, or `fish`)

---

## Configuration
Before running the agent, you will need to configure your environment variables to authenticate with the Gemini API. 

1. Create your own local `.env` file:
```bash
   touch .env
```
2. Open the newly created `.env` file and add your API keys. 

---

## Installation
This project uses `uv` for Python package management. 

**1. Install `uv`**
If you don't already have `uv` installed, you can install it via the official standalone installer:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
*(Check the [official Astral documentation](https://github.com/astral-sh/uv) for other installation methods.)*

**2. Install Dependencies**
Navigate to the project directory and run the sync command. This will automatically create the virtual environment (`.venv`) and install all required dependencies from the `pyproject.toml` and `uv.lock` files:
```bash
uv sync
```

**3. Activate the Virtual Environment (Optional)**
If you are running the project using `uv run main.py`, `uv` will automatically use the virtual environment. However, if you want to activate it manually:
```bash
# For bash or zsh:
source .venv/bin/activate

# For fish:
source .venv/bin/activate.fish
```

---

## Usage
To start the agent, ensure your virtual environment is activated and your `.env` file is configured. You can pass your task directly to the agent via the CLI.

Here is an example of the agent autonomously fixing a buggy calculator application:

```bash
> uv run main.py "fix my calculator app, it's not starting correctly"

# Calling function: get_files_info
# Calling function: get_file_content
# Calling function: write_file
# Calling function: run_python_file
# Calling function: write_file
# Calling function: run_python_file

# Final response:
# Great! The calculator app now seems to be working correctly. The output shows the expression and the result in a formatted way.
```
