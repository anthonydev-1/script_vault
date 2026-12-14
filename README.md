# script_vault

**A collection of useful scripts, tools, and automation utilities.**

> [!NOTE]
> The maintained script directory is `devTools/`. Use this directory when browsing, running, or contributing scripts.
>
> The repository also contains a legacy `developerTools/` directory. Its contents may be outdated; equivalent maintained scripts are in `devTools/`.

The repository currently documents six scripts: four Python scripts and two Bash scripts. The languages represented in the repository also include Go.

See [CHANGELOG.md](changelog.md) for updates.

## Languages

- Bash
- Python
- Go

## Scripts

| Script file | OS | Use |
| :--- | :---: | :--- |
| [create_project.py](devTools/createProject/create_project.py) | | Creates project folders and starter files for supported languages and extensions, including relevant modules, packages, or crates. |
| [create_project.sh](devTools/createProject/create_project.sh) | | Shell implementation of the project creator. |
| [git_to.py](devTools/gitAutomation/autoGit/git_to.py) | | Automates Git commits and pushes. |
| [system.sh](systemAdmin/system.sh) | | Displays Linux distribution, user, hostname, CPU, and disk information. |
| [node_update.py](devTools/vUpdate/node_update.py) | | Helps add or update Node.js versions. |
| [add_script.py](add_script.py) | Windows / PowerShell | Adds a PowerShell function for launching a script from any directory. |

**OS:** The OS column indicates where a script has been tested. Linux is the currently documented platform for the Bash and development utilities. `add_script.py` is intended for Windows with PowerShell. See [Issue #1](https://github.com/migz-0day/script_vault/issues/1) for platform-related notes.

## Getting Started

### 1. Clone the repository

To clone the original project:

```bash
git clone https://github.com/migz-0day/script_vault.git
cd script_vault
```

If you want to work on your own fork, clone your fork's URL instead.

## Running the Scripts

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

On Windows, you can add wrapper functions to your PowerShell profile to run Python scripts from any directory.

**1. Open your PowerShell profile:**

```powershell
notepad $PROFILE
```

**2. Add the functions below.** Replace `C:\\path\\to\\script_vault` with the actual location of your cloned repository. You can rename the commands to whatever you prefer.

```powershell
function newproject {
    & python "C:\\path\\to\\script_vault\\devTools\\createProject\\create_project.py" @args
}

function autogit {
    & python "C:\\path\\to\\script_vault\\devTools\\gitAutomation\\autoGit\\git_to.py" @args
}

function nodeupt {
    & python "C:\\path\\to\\script_vault\\devTools\\vUpdate\\node_update.py" @args
}
```

**3. Save the file and reload your profile:**

```powershell
. $PROFILE
```

### Method 3: Use add_script.py (Recommended for PowerShell users)

`add_script.py` creates a PowerShell function for a script or executable. After adding the function, you can run the selected file from any directory using the command name you chose.

**Supported file types:**

| Extension | How it is launched | Requirement |
| :--- | :--- | :--- |
| `.py` | Python | Python available on PATH |
| `.ps1` | PowerShell | PowerShell |
| `.bat`, `.cmd` | Windows command processor | Windows |
| `.go` | `go run` | Go available on PATH |
| `.exe` | Direct execution | Windows executable |

> [!NOTE]
> This utility edits your PowerShell profile and is intended for Windows. It does not install the runtimes listed above. Make sure the relevant runtime is installed and available on PATH. Go source files are run with `go run`; compiled executables use the `.exe` extension.

**1. Open your PowerShell profile:**

```powershell
notepad $PROFILE
```

**2. Add a function pointing to `add_script.py`:**

The file is in the root of `script_vault`. Replace the example path with your actual repository location. You can rename `addscript` if you prefer another command.

```powershell
function addscript {
    & python "C:\\path\\to\\script_vault\\add_script.py" @args
}
```

**3. Save the file and reload your profile:**

```powershell
. $PROFILE
```

**4. Run the command:**

```powershell
addscript
```

Follow the prompts to enter:
- The command name you want to use.
- The full path to the script or executable.

The utility validates the command name and file extension, then appends the wrapper function to your PowerShell profile.

Example output:

![add_script_example](./assets/add_script.png)

## Contributing

Contributions are welcome! You can contribute by:

- Submitting a new script.
- Fixing bugs.
- Improving documentation or usage examples.
- Writing tests.
- Suggesting new tools or categories.

## Before Submitting a Contribution

1. Check whether a similar script already exists. A different language implementation may still be useful.
2. Place your script in the appropriate category, if one exists.
3. Include a clear description and usage instructions.
4. Document dependencies and supported platforms.
5. Test your changes and remove secrets or personal information.
6. Read [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

## Security

Scripts in this repository may affect files, systems, networks, or other resources.

- Review code before executing it.
- Use scripts only on systems and resources you own or are authorized to manage.
- Explain potentially destructive actions clearly.
- Review any script before adding it to your PowerShell profile.

## Script Documentation

Each script should include enough information for others to understand and use it.

Documentation should state:

- Purpose.
- Requirements and dependencies.
- Supported operating systems.
- Usage and examples.
- Configuration.
- Safety considerations.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for the applicable terms.
