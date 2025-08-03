#!/usr/bin/env python3
'''
MANAGE VIRTUAL ENVIRONMENTS

Usage:
    python main.py <command>

Commands:
    create <name>       Create a new virtual environment
    delete <name>       Delete a virtual environment
    activate <name>     Activate a virtual environment
    link <name>         Link the virtual environment to the current directory
    unlink              Remove the link to the virtual environment in the current directory
    help                Display this help message
    deactivate          Deactivate the current virtual environment
    list                List all virtual environments
'''
def help():
    print("Available commands:")
    print("  create <name> - Create a new virtual environment")
    print("  delete <name> - Delete an existing virtual environment")
    print("  activate <name> - Activate an existing virtual environment")
    print("  list - List all virtual environments")
    print("  link <name> - Link the virtual environment to the current directory")
    print("  unlink - Remove the link to the virtual environment in the current directory")
    print("  help - Display this help message")
    sys.exit(1)

import os
import sys
import tempfile

home_dir = os.path.expanduser("~")
venv_dir = os.path.join(home_dir, ".virtualenvs")
args = sys.argv
if len(args) < 2:
    help()
command = args[1]

def init_venv_dir():
    """
    Initializes the virtual environment directory.

    Returns:
        str: The path to the virtual environment directory.
    """
    if not os.path.exists(venv_dir):
        os.makedirs(venv_dir)

init_venv_dir()

def look_for_binary(name):
    """
    Looks for a binary executable in the system PATH.

    Args:
        name (str): The name of the binary executable to look for.

    Returns:
        str: The path to the binary executable, or None if not found.
    """
    for path in os.environ["PATH"].split(os.pathsep):
        binary_path = os.path.join(path, name)
        if os.path.isfile(binary_path) and os.access(binary_path, os.X_OK):
            return binary_path

    return None

def look_for_python():
    """
    Looks for a Python executable in the system PATH.

    Returns:
        str: The path to the Python executable, or None if not found.
    """
    python3_path = look_for_binary("python3")
    if python3_path:
        return python3_path

    python_path = look_for_binary("python")
    if python_path:
        return python_path

    return None

python_path = look_for_python()

def get_current_venv():
    """
    Returns the name of the currently active virtual environment, or None if no environment is active.
    """
    active_venv = os.environ.get("VIRTUAL_ENV") or None
    if active_venv:
        return os.path.basename(active_venv)
    else:
        return None

def create_env(name):
    """
    Creates a new virtual environment with the given name.

    Args:
        name (str): The name of the virtual environment to create.

    Returns:
        bool: True if the environment was created successfully, False otherwise.
    """
    current_env = get_current_venv()
    if current_env == name:
        print(f"Virtual environment '{name}' cannot be created while it is active")
        return False

    if not name or not name.strip():
        print("Please provide a name for the virtual environment")
        return False
    elif os.path.exists(os.path.join(venv_dir, name)):
        print(f"Virtual environment '{name}' already exists")
        return False

    os.system(f"{python_path} -m venv {venv_dir}/{name}")
    print(f"Virtual environment '{name}' created")




def activate_env(name):
    """
    Activates the specified virtual environment. if no name is provided, it defaults to ".venv".
     """
    if not name or not name.strip() and os.path.exists(".venv"):
        name = ".venv"
    if not name or not name.strip():
        print("Please provide a name for the virtual environment")
        return False

    print("Activating environment...", name)

    if name == ".venv":
        bin_path = os.path.join(os.getcwd(), '.venv', 'bin', 'activate')
    else:
        if not os.path.exists(os.path.join(venv_dir, name)):
            print(f"Virtual environment '{name}' does not exist")
            return False
        bin_path = os.path.join(venv_dir, name, 'bin', 'activate')

    # Start a new bash shell sourcing both .bashrc and the venv's activate script
    bashrc_path = os.path.expanduser("~/.bashrc")
    rcfile_content = f"source {bashrc_path}\nsource {bin_path}\n"
    with tempfile.NamedTemporaryFile("w", delete=False) as rcfile:
        rcfile.write(rcfile_content)
        rcfile_path = rcfile.name
    os.execlpe("bash", "bash", "--rcfile", rcfile_path, os.environ)

def link_env(name):
    """
    Link the virtual environment to the current directory for vscode or other IDEs.
    """
    if not name or not name.strip():
        print("Please provide a name for the virtual environment")
        return False
    elif not os.path.exists(os.path.join(venv_dir, name)):
        print(f"Virtual environment '{name}' does not exist")
        return False

    os.system(f"ln -s {os.path.join(venv_dir, name)} .venv")
    print(f"Linking virtual environment '{name}' to current directory")

def remove_link():
    """
    Remove the link to the virtual environment in the current directory.
    """
    if os.path.exists(".venv"):
        os.remove(".venv")
        print("Removed link to virtual environment in current directory")
    else:
        print("No link to remove in current directory")

def delete_env(name):
    if not name or not name.strip():
        print("Please provide a name for the virtual environment")
        return False
    elif not os.path.exists(os.path.join(venv_dir, name)):
        print(f"Virtual environment '{name}' does not exist")
        return False
    os.system(f"rm -rf {venv_dir}/{name}")
    print(f"Virtual environment '{name}' deleted")

def deactivate_env():
    """
    Deactivates the current virtual environment.
    """
    if get_current_venv() is None:
        return

    os.system("deactivate")

def list_envs():
    current_venv = get_current_venv()
    venvs = os.listdir(venv_dir)
    for venv in venvs:
        if venv == current_venv:
            print(f"{venv}*")
        else:
            print(f"{venv}")



match command:
    case "create":
        if not create_env(args[2].strip()):
            sys.exit(1)
    case "delete":
        if not delete_env(args[2].strip()):
            sys.exit(1)
    case "activate":
        if len(args) < 3:
            name = ""
        else:
            name = args[2].strip()
        activate_env(name)
    case "deactivate":
        deactivate_env()
    case "list":
        list_envs()
    case "link":
        name = args[2] or ""
        link_env(name)
        sys.exit(1)
    case "unlink":
        remove_link()
        sys.exit(1)
    case "help":
        help()
    case _:
        print("Invalid command")
        sys.exit(1) 
