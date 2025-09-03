#!/bin/bash

# Setup script for AMP Toolbox Playground

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
TOOLS_DIR="$REPO_DIR/tools"

echo "Setting up AMP Toolbox environment..."

# Create tools directory if it doesn't exist
mkdir -p "$TOOLS_DIR"

# Set AMP_TOOLBOX environment variable
export AMP_TOOLBOX="$TOOLS_DIR"

# Add to shell profile
SHELL_PROFILE=""
if [[ "$SHELL" == *"zsh"* ]]; then
    SHELL_PROFILE="$HOME/.zshrc"
elif [[ "$SHELL" == *"bash"* ]]; then
    SHELL_PROFILE="$HOME/.bashrc"
fi

if [[ -n "$SHELL_PROFILE" ]]; then
    echo "Adding AMP_TOOLBOX to $SHELL_PROFILE"
    echo "" >> "$SHELL_PROFILE"
    echo "# AMP Toolbox" >> "$SHELL_PROFILE"
    echo "export AMP_TOOLBOX=\"$TOOLS_DIR\"" >> "$SHELL_PROFILE"
    echo "Environment variable added to $SHELL_PROFILE"
    echo "Run 'source $SHELL_PROFILE' or restart your terminal to apply changes."
fi

echo "AMP_TOOLBOX set to: $AMP_TOOLBOX"
echo "Tools directory: $TOOLS_DIR"
echo ""
echo "To create a new tool, run:"
echo "./setup/tool-generator.py 'Your tool description here'"
