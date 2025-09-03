#!/usr/bin/env node

const action = process.env.TOOLBOX_ACTION;

if (action === 'describe') {
    process.stdout.write([
        'name: {{TOOL_NAME}}',
        'description: {{TOOL_DESCRIPTION}}',
        '{{TOOL_PARAMETERS}}'
    ].join('\n'));
} else if (action === 'execute') {
    const input = require('fs').readFileSync(0, 'utf-8').trim();
    const params = {};
    
    // Parse key-value pairs from stdin
    input.split('\n').forEach(line => {
        const [key, ...valueParts] = line.split(': ');
        if (key && valueParts.length > 0) {
            params[key] = valueParts.join(': ');
        }
    });
    
    // Tool implementation goes here
    {{TOOL_IMPLEMENTATION}}
}
