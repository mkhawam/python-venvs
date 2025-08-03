#!/bin/bash

# This script is used to install the Python virtual environment management tool.

completion_code=$(cat _venvs_complete.sh)


# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python is not installed. Please install Python 3 to use this script."
    exit 1
fi

# install on path, e.g. /usr/local/bin else install in user .local/bin
if [ -z "$1" ]; then
    INSTALL_DIR="$HOME/.local/bin"

    if [[ ! echo "$PATH" | grep -q "$INSTALL_DIR" ]]; then
        echo "export PATH=\"\$PATH:$INSTALL_DIR\"" >> "$HOME/.bashrc"
    fi
    echo "$completion_code" >> "$HOME/.bashrc" 

elif [ "$1" == "-g" ]; then
    INSTALL_DIR="/usr/local/bin"

    if [[ ! echo "$PATH" | grep -q "$INSTALL_DIR" ]]; then
        echo "export PATH=\"\$PATH:$INSTALL_DIR\"" >> "/etc/bash.bashrc"
    fi
    echo "$completion_code" >> "/etc/bash.bashrc"
fi

cp venvs.py "$INSTALL_DIR/venvs"
chmod +x "$INSTALL_DIR/venvs"



