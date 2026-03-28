🌍 *Read this in: [Español](README.es.md)*

# Comandia

**Comandia** is an Artificial Intelligence assistant (powered by Google's `gemini-3-flash-preview` model) integrated directly into your terminal. 

The **MAIN goal** of this tool is **EDUCATIONAL**: it is strictly designed to help developers and system administrators learn how to use the terminal. Whenever you don't know a command, you can ask Comandia in natural language. The tool returns the exact command you need and allows you to ask for detailed, step-by-step explanations to foster learning.

## Features

- **Natural Language to Command:** Describe what you want to achieve, and Comandia will provide the exact command.
- **Educational Explanations:** Use the `-e` flag to get a detailed breakdown of how the command works.
- **Cross-Platform Support:** By default, Comandia assumes you are using Linux/Bash, but it also natively supports Windows CMD, PowerShell, and macOS via simple flags.

## Prerequisites

- Python 3.7 or higher
- A Google Gemini API Key

## Installation

Follow these steps to install and configure Comandia on your system.

### 1. Clone the repository

```bash
git clone https://github.com/carlosmolina55/comandia.git
cd comandia
```

### 2. Create a virtual environment (Optional but Recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Linux/macOS:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the root of the project (if it doesn't already exist) or modify it. You must add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Add Comandia to your System PATH

Adding the tool to your PATH allows you to run `comandia` globally from any folder in your terminal. This is a vital step for the command to work seamlessly.

#### For Linux / Git Bash (macOS)
1. Open your shell configuration file (e.g., `~/.bashrc`, `~/.zshrc`, or `~/.bash_profile`):
   ```bash
   nano ~/.bashrc
   ```
2. Add the following line at the end of the file (replace `/path/to/comandia/folder` with the actual absolute path to the project directory):
   ```bash
   export PATH="$PATH:/path/to/comandia/folder"
   ```
3. Save and reload the configuration:
   ```bash
   source ~/.bashrc
   ```

#### For Windows
1. Open the Start Menu and search for **"Environment Variables"** (or *Variables de entorno*).
2. Click on **"Edit the system environment variables"**.
3. In the System Properties window, click the **"Environment Variables..."** button.
4. Under "User variables" or "System variables", find the `Path` variable, select it, and click **Edit**.
5. Click **New** and paste the absolute path to your `comandia` folder (e.g., `C:\Users\YourUser\Documents\comandia`).
6. Click **OK** on all windows to save the changes.
7. Restart your terminal (CMD or PowerShell).

## Usage & Examples

By default, Comandia assumes you are working on **Linux/Bash**.

### Default Usage (Linux/Bash)

Simply ask what you want to do:

```bash
comandia "find all python files in the current directory"
```
**Output:**
```bash
find . -name "*.py"
```

### The Star Feature: Educational Explanations (`-e` / `--explicar`)

If you want to understand *what* the command does step by step, add the `-e` flag. This is the core educational feature of Comandia!

```bash
comandia "find all python files in the current directory" -e
```
**Output:**
```
Command:
find . -name "*.py"

Explanation:
- `find`: The command used to search for files and directories.
- `.`: Specifies that the search should start in the current directory.
- `-name "*.py"`: Tells find to look for files that match the pattern "*.py" (any file ending in .py).
```

### Other Systems

Use flags to specify if you need commands for a different operating system:
- `-w` or `--windows`: Windows CMD
- `-p` or `--powershell`: Windows PowerShell
- `-m` or `--mac`: macOS
- `-h` or `--help`: Show the help menu with all options

```bash
# Example for Windows PowerShell:
comandia "list all hidden files" -p
```

## Credits

Creado por Carlos Molina Martinez. GitHub: [@carlosmolina55](https://github.com/carlosmolina55)
