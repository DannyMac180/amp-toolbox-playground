#!/bin/bash

if [ "$TOOLBOX_ACTION" = "describe" ]; then
    echo "name: {{TOOL_NAME}}"
    echo "description: {{TOOL_DESCRIPTION}}"
    echo "{{TOOL_PARAMETERS}}"
elif [ "$TOOLBOX_ACTION" = "execute" ]; then
    # Read parameters from stdin
    while IFS=': ' read -r key value; do
        case $key in
            # Add parameter handling here
            *) echo "Unknown parameter: $key" >&2 ;;
        esac
    done
    
    # Tool implementation goes here
    {{TOOL_IMPLEMENTATION}}
fi
