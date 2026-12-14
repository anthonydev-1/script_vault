# script_vault

**A collection of useful scripts, tools, and automation utilities.**

> [!NOTE]
> The current script directory is `devTools/`. This is the maintained directory that receives updates.
>
> The repository also contains a legacy `developerTools/` directory. It may contain outdated scripts. The corresponding scripts are available in `devTools/`, so use `devTools/` whenever possible.

- The repository currently includes 6 scripts: 4 Python scripts and 2 Bash scripts.
- Visit [CHANGELOG.md](changelog.md) to see what's new.

## Languages

- Bash
- Python
- Go

## Scripts

| Script file | OS | Use |
| :--- | :---: | :--- |
| [create_project.py](devTools/createProject/create_project.py) | | Creates folders and files for a selected programming language based on the file extension. Supports modules, packages, and crates. |
| [create_project.sh](devTools/createProject/create_project.sh) | | Performs the same function as `create_project.py`. |
| [git_to.py](devTools/gitAutomation/autoGit/git_to.py) | | Automates Git commits and pushes. |
| [system.sh](systemAdmin/system.sh) | | Displays Linux system information, including distribution, username, hostname, CPU information, and disk usage. |
| [node_update.py](devTools/vUpdate/node_update.py) | | Quickly adds or updates Node.js versions. |
| [add_script.py](add_script.py) | | Creates PowerShell wrapper functions for running scripts from any directory. |

**OS:** The OS column indicates the operating systems on which scripts have been tested and confirmed to work. Currently, Linux is the documented supported platform. See [Issue #1](https://github.com/migz-0day/script_vault/issues/1) for platform-related notes.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/migz-0day/script_vault.git
cd script_vault
```

## To Run

There are three methods for running the scripts. **Method 3 is recommended.**

### Method 1: Run scripts manually

For Python scripts:

```bash
python devTools/createProject/create_project.py

python devTools/gitAutomation/autoGit/git_to.py

python devTools/vUpdate/node_update.py
```

For Bash scripts:

```bash
bash devTools/createProject/create_project.sh

bash systemAdmin/system.sh
```

### Method 2: Create PowerShell wrapper functions manually

To run Python scripts from any directory without typing their full paths, add wrapper functions to your PowerShell profile.

**1. Open your PowerShell profile:**

```powershell
notepad $PROFILE
```

**2. Add the following functions:**

Replace `C:\path\to\script_vault` with the actual location of your cloned repository.

You can rename the commands (`newproject`, `autogit`, and `nodeupt`) to whatever you prefer.

```powershell
function newproject {
    python "C:\path\to\script_vault\devTools\createProject\create_project.py" @args
}

function autogit {
    python "C:\path\to\script_vault\devTools\gitAutomation\autoGit\git_to.py" @args
}

function nodeupt {
    python "C:\path\to\script_vault\devTools\vUpdate\node_update.py" @args
}
```

**3. Save the file and reload your PowerShell profile:**

```powershell
. $PROFILE
```

You can now use the commands from any directory.

### Method 3: Use add_script.py (Recommended)

`add_script.py` automates the creation of PowerShell wrapper functions, allowing you to run scripts from any directory without manually creating shortcuts.

**Currently supported file types:**

| Extension | Description |
| :--- | :--- |
| `.py` | Runs Python scripts using Python. |
| `.ps1` | Runs PowerShell scripts using PowerShell. |

> [!NOTE]
> Batch (`.bat`, `.cmd`) and Go scripts are not currently supported correctly. Support for these file types may be added in future updates.

**1. Open your PowerShell profile:**

```powershell
notepad $PROFILE
```

**2. Add the following function:**

The `add_script.py` file is located in the root directory of `script_vault`.

Replace the example path with the actual location of your cloned repository. You can rename `addscript` to any command you prefer.

```powershell
function addscript {
    python "C:\path\to\script_vault\add_script.py" @args
}
```

**3. Save the file and reload your PowerShell profile:**

```powershell
. $PROFILE
```

**4. Run the command:**

```powershell
addscript
```

Follow the prompts:

- Enter the command name you want to use.
- Enter the full path to the script you want to automate.

The program will create a wrapper function in your PowerShell profile.

Below is an example of what happens when `add_script.py` is executed:

![add_script_example](./assets/add_script.png)

## Contributing

Contributions are welcome!

You can contribute by:

- Submitting a new script.
- Fixing bugs.
- Adding or correcting documentation and usage examples.
- Writing tests.
- Suggesting new tools or categories.

## Before Submitting a Contribution

1. Check whether a similar script already exists. If it uses a different language (Go, PowerShell, etc.), it may still be acceptable.
2. Place your script in the appropriate category, if one exists.
3. Include a clear description and usage instructions.
4. Document dependencies and supported platforms.
5. Test your script and remove secrets or personal information.
6. Read [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

## Security

Scripts in this repository may affect files, systems, networks, or other resources depending on their functionality.

- Review code before executing it.
- Use security tools on systems you own.
- Contributors should explain any potentially destructive actions.

## Script Documentation

Each script should include enough information for others to understand and use it.

**Documentation should state:**

- Purpose.
- Requirements and dependencies, if any.
- Supported operating systems.
- Usage and examples.
- Configuration.
- Safety considerations.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for the applicable terms.
