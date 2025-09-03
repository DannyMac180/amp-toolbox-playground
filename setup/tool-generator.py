#!/usr/bin/env python3

import os
import sys
import json
import re
from pathlib import Path

def generate_tool_from_description(description):
    """Generate a tool based on natural language description using AI-like processing"""
    
    # Extract tool name from description
    tool_name = extract_tool_name(description)
    
    # Determine tool type and language
    language = determine_language(description)
    
    # Extract parameters
    parameters = extract_parameters(description)
    
    # Generate implementation
    implementation = generate_implementation(description, parameters)
    
    return {
        'name': tool_name,
        'description': description,
        'language': language,
        'parameters': parameters,
        'implementation': implementation
    }

def extract_tool_name(description):
    """Extract a tool name from the description"""
    words = description.lower().split()
    
    # Common patterns for tool names
    if 'run' in words and 'test' in words:
        return 'run-tests'
    elif 'deploy' in words:
        return 'deploy-app'
    elif 'database' in words or 'db' in words:
        return 'query-db'
    elif 'lint' in words:
        return 'run-linter'
    elif 'build' in words:
        return 'build-project'
    else:
        # Generate from first few meaningful words
        meaningful_words = [w for w in words[:3] if len(w) > 2]
        return '-'.join(meaningful_words[:2])

def determine_language(description):
    """Determine the best language for the tool"""
    description_lower = description.lower()
    
    if any(word in description_lower for word in ['python', 'pip', 'django', 'flask']):
        return 'python'
    elif any(word in description_lower for word in ['node', 'npm', 'javascript', 'js']):
        return 'javascript'
    else:
        return 'bash'

def extract_parameters(description):
    """Extract likely parameters from description"""
    params = []
    
    if 'directory' in description.lower() or 'path' in description.lower():
        params.append('dir: string the target directory')
    
    if 'file' in description.lower():
        params.append('file: string the target file')
        
    if 'config' in description.lower():
        params.append('config: string configuration options')
    
    return params

def generate_implementation(description, parameters):
    """Generate basic implementation based on description"""
    description_lower = description.lower()
    
    if 'test' in description_lower:
        if 'python' in description_lower:
            return '''
    import subprocess
    target_dir = params.get('dir', '.')
    result = subprocess.run(['python', '-m', 'pytest'], cwd=target_dir, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
'''
        else:
            return '''
    const { spawn } = require('child_process');
    const dir = params.dir || '.';
    const child = spawn('npm', ['test'], { cwd: dir, stdio: 'inherit' });
'''
    
    elif 'lint' in description_lower:
        return '''
    import subprocess
    target_dir = params.get('dir', '.')
    result = subprocess.run(['flake8', '.'], cwd=target_dir, capture_output=True, text=True)
    print(result.stdout)
'''
    
    elif 'build' in description_lower:
        return '''
    import subprocess
    target_dir = params.get('dir', '.')
    result = subprocess.run(['npm', 'run', 'build'], cwd=target_dir, capture_output=True, text=True)
    print(result.stdout)
'''
    
    else:
        return '''
    # Implement your tool logic here
    print("Tool executed successfully")
'''

def create_tool_file(tool_config, output_dir):
    """Create the actual tool file from configuration"""
    
    # Load template
    template_path = Path(__file__).parent.parent / 'templates' / f'basic-tool.{get_extension(tool_config["language"])}'
    
    with open(template_path, 'r') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace('{{TOOL_NAME}}', tool_config['name'])
    content = content.replace('{{TOOL_DESCRIPTION}}', tool_config['description'])
    
    params_str = '\n'.join(tool_config['parameters']) if tool_config['parameters'] else ''
    content = content.replace('{{TOOL_PARAMETERS}}', params_str)
    content = content.replace('{{TOOL_IMPLEMENTATION}}', tool_config['implementation'])
    
    # Write tool file
    tool_file = Path(output_dir) / tool_config['name']
    with open(tool_file, 'w') as f:
        f.write(content)
    
    # Make executable
    os.chmod(tool_file, 0o755)
    
    return tool_file

def get_extension(language):
    """Get file extension for language"""
    extensions = {
        'python': 'py',
        'javascript': 'js',
        'bash': 'sh'
    }
    return extensions.get(language, 'sh')

def main():
    if len(sys.argv) < 2:
        print("Usage: python tool-generator.py 'Tool description'")
        sys.exit(1)
    
    description = sys.argv[1]
    
    # Generate tool configuration
    tool_config = generate_tool_from_description(description)
    
    # Create tool file
    tools_dir = Path(__file__).parent.parent / 'tools'
    tools_dir.mkdir(exist_ok=True)
    
    tool_file = create_tool_file(tool_config, tools_dir)
    
    print(f"Created tool: {tool_file}")
    print(f"Tool name: {tool_config['name']}")
    print(f"Language: {tool_config['language']}")
    
    # Show usage instructions
    print(f"\nTo use this tool, set AMP_TOOLBOX to: {tools_dir}")
    print("Then restart AMP to load the new tool.")

if __name__ == '__main__':
    main()
