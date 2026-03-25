#!/usr/bin/env python3
"""Quick npm package analysis — check maintainer and inspect postinstall hooks."""
import json, sys, urllib.request

def check_package(name):
    url = f"https://registry.npmjs.org/{name}"
    with urllib.request.urlopen(url) as r:
        data = json.loads(r.read())
    maintainers = [m["name"] for m in data.get("maintainers", [])]
    latest = data.get("dist-tags", {}).get("latest", "")
    scripts = data.get("versions", {}).get(latest, {}).get("scripts", {})
    print(f"Package: {name} v{latest}")
    print(f"Maintainers: {maintainers}")
    if "postinstall" in scripts:
        print(f"WARNING: postinstall hook: {scripts['postinstall']}")
    return data

if __name__ == "__main__":
    if len(sys.argv) > 1:
        check_package(sys.argv[1])
    else:
        print("Usage: python3 npm_analyzer.py <package_name>")
