#!/usr/bin/env python3
import json
import os
import re

def parse_frontmatter(content):
    match = re.match(r'^---\n(.*?)\n---\n(.*)$', content, re.DOTALL)
    if not match:
        return None, content
    
    frontmatter_text = match.group(1)
    body = match.group(2)
    
    frontmatter = {}
    for line in frontmatter_text.split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            frontmatter[key.strip()] = value.strip().strip("'\"")
    
    return frontmatter, body

def convert_md_to_json(md_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    frontmatter, body = parse_frontmatter(content)
    if not frontmatter:
        return None
    
    agent_config = {
        "name": frontmatter.get('name', ''),
        "description": frontmatter.get('description', ''),
        "prompt": body.strip(),
        "tools": ["read", "write", "shell", "grep", "glob", "delegate"],
        "resources": []
    }
    
    return agent_config

def main():
    os.makedirs('agents', exist_ok=True)
    
    for filename in os.listdir('.'):
        if filename.endswith('.md') and filename != 'README.md':
            agent_config = convert_md_to_json(filename)
            if agent_config:
                json_filename = filename.replace('.md', '.json')
                json_path = os.path.join('agents', json_filename)
                
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(agent_config, f, indent=2, ensure_ascii=False)
                
                print(f"✓ {filename} -> agents/{json_filename}")

if __name__ == '__main__':
    main()
