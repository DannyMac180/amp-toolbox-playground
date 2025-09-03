#!/usr/bin/env python3

import os
import sys

action = os.environ.get('TOOLBOX_ACTION')

if action == 'describe':
    print('name: {{TOOL_NAME}}')
    print('description: {{TOOL_DESCRIPTION}}')
    print('{{TOOL_PARAMETERS}}')
elif action == 'execute':
    input_data = sys.stdin.read().strip()
    params = {}
    
    # Parse key-value pairs from stdin
    for line in input_data.split('\n'):
        if ':' in line:
            key, value = line.split(': ', 1)
            params[key] = value
    
    # Tool implementation goes here
    {{TOOL_IMPLEMENTATION}}
