import os
import json


def is_nodejs_project(path):
    package_json_path = os.path.join(path, 'package.json')

    if not os.path.isfile(package_json_path):
        return False

    try:
        with open(package_json_path, 'r', encoding='utf-8') as f:
            package_json = json.load(f)
        # Check if it's a valid Node.js project (has name or dependencies)
        if 'name' in package_json or 'dependencies' in package_json or 'devDependencies' in package_json:
            return True
    except Exception:
        return False

    return False


def scan_for_nodejs_projects(root_dir):
    nodejs_projects = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Skip node_modules directories to avoid scanning them
        if 'node_modules' in dirnames:
            dirnames.remove('node_modules')
        if is_nodejs_project(dirpath):
            nodejs_projects.append(dirpath)
            dirnames.clear()  # Avoid scanning subdirs of this project
    return nodejs_projects
