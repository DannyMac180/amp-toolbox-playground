# AMP Toolbox Usage Guide

## Quick Setup

1. **Initialize the environment:**
   ```bash
   ./setup/setup-environment.sh
   ```

2. **Create your first tool:**
   ```bash
   ./setup/tool-generator.py "Run Python tests in a project directory"
   ```

3. **Test the tool:**
   ```bash
   cd tools
   TOOLBOX_ACTION=describe ./your-tool-name
   ```

## Creating Tools

### Using the Generator

The tool generator analyzes your natural language description and creates an appropriate tool:

```bash
# Examples
./setup/tool-generator.py "Deploy the application to staging environment"
./setup/tool-generator.py "Run linting checks on JavaScript files"
./setup/tool-generator.py "Query the development database with SQL"
./setup/tool-generator.py "Build and package the Docker container"
```

### Manual Creation

1. Copy a template from `templates/`
2. Replace placeholders:
   - `{{TOOL_NAME}}`: Unique identifier
   - `{{TOOL_DESCRIPTION}}`: What the tool does
   - `{{TOOL_PARAMETERS}}`: Input parameters
   - `{{TOOL_IMPLEMENTATION}}`: Tool logic

3. Make executable: `chmod +x tools/your-tool`

## Tool Structure

Every tool must handle two actions:

### Describe Action
When `TOOLBOX_ACTION=describe`, output metadata:
```
name: my-tool
description: What this tool does
param1: type description of parameter
param2: type description of parameter
```

### Execute Action
When `TOOLBOX_ACTION=execute`, read parameters from stdin and perform the action.

## Parameter Formats

### Simple Key-Value
```
dir: /path/to/project
file: config.json
```

### JSON Schema (Advanced)
Output a JSON schema during describe action for complex parameters:
```json
{
  "type": "object",
  "properties": {
    "files": {"type": "array", "items": {"type": "string"}},
    "config": {"type": "object"}
  }
}
```

## Best Practices

1. **Error Handling**: Always handle errors gracefully
2. **Security**: Validate inputs, don't expose secrets
3. **Documentation**: Clear descriptions help Amp choose the right tool
4. **Cross-platform**: Consider different operating systems
5. **Dependencies**: Document any required tools or libraries

## Testing Tools

Test your tools manually:

```bash
# Test describe action
TOOLBOX_ACTION=describe ./tools/my-tool

# Test execute action
echo "param1: value1" | TOOLBOX_ACTION=execute ./tools/my-tool
```

## Environment Variables

- `AMP_TOOLBOX`: Points to your tools directory
- `TOOLBOX_ACTION`: Set by Amp (`describe` or `execute`)

## Examples

See the `examples/` directory for working tool implementations.
