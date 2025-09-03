# AMP Toolbox Playground

A repository for setting up and managing Amp toolbox tools. This system allows users to describe tools they want to add to the Amp toolbox, and Amp will automatically set them up with proper configuration, documentation, and security considerations.

## Quick Start

1. Describe the tool you want to add
2. Run the setup script
3. Start using the tool with Amp

## Directory Structure

- `tools/` - Contains all toolbox scripts
- `templates/` - Tool templates for different languages
- `setup/` - Setup and configuration scripts
- `examples/` - Example tools and usage patterns

## Environment Setup

Set the `AMP_TOOLBOX` environment variable to point to the `tools` directory:

```bash
export AMP_TOOLBOX=$(pwd)/tools
```

## Adding Tools

Use the tool generator to create new tools based on your description:

```bash
./setup/generate-tool.sh "Your tool description here"
```

## Tool Requirements

All tools must:
- Be executable scripts
- Handle `TOOLBOX_ACTION=describe` to output metadata
- Handle `TOOLBOX_ACTION=execute` to perform actions
- Read parameters from stdin when executing
