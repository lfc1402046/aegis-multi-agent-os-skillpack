#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aegis Skill Pack Schema 校验脚本
校验所有 skill.yaml 文件格式是否符合 schema
"""
import os
import sys
import yaml
import json
import jsonschema

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILLS_DIR = os.path.join(SCRIPT_DIR, "..", "skills")
SCHEMA_PATH = os.path.join(SCRIPT_DIR, "..", "schemas", "skill-schema.json")


def load_schema():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_skill_file(skill_id, filepath, schema):
    errors = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        return [f"YAML parse error: {e}"]
    except FileNotFoundError:
        return ["File not found"]
    
    try:
        jsonschema.validate(data, schema)
    except jsonschema.ValidationError as e:
        errors.append(f"Validation error: {e.message}")
    except jsonschema.SchemaError as e:
        errors.append(f"Schema error: {e.message}")
    
    return errors


def check_skill_references(skills_dir):
    """检查 Skill ID 引用是否有效"""
    skill_ids = set()
    for name in os.listdir(skills_dir):
        skill_ids.add(name)
    
    dangling_refs = []
    
    for skill_id in sorted(skill_ids):
        skill_path = os.path.join(skills_dir, skill_id, "skill.yaml")
        if not os.path.exists(skill_path):
            continue
        try:
            with open(skill_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
        except:
            continue
        
        # Check requires in trigger
        trigger = data.get("skill", {}).get("trigger", {})
        if "requires" in trigger:
            for req in trigger["requires"]:
                if req not in skill_ids:
                    dangling_refs.append(f"{skill_id}: requires {req} (not found)")
        
        # Check eval criteria
        ev = data.get("skill", {}).get("evaluation", {})
        if "criteria" in ev:
            # Criteria present - good
            pass
    
    return dangling_refs


def main():
    schema = load_schema()
    
    total = 0
    passed = 0
    failed = []
    
    if not os.path.exists(SKILLS_DIR):
        print(f"Skills directory not found: {SKILLS_DIR}")
        return 1
    
    for skill_id in sorted(os.listdir(SKILLS_DIR)):
        skill_path = os.path.join(SKILLS_DIR, skill_id, "skill.yaml")
        if not os.path.exists(skill_path):
            continue
        
        total += 1
        errors = validate_skill_file(skill_id, skill_path, schema)
        
        if errors:
            failed.append((skill_id, errors))
        else:
            passed += 1
            print(f"  [PASS] {skill_id}")
    
    print(f"\n{'='*50}")
    print(f"Schema Validation Results: {passed}/{total} passed")
    
    if failed:
        print(f"\nFailed ({len(failed)}):")
        for skill_id, errors in failed:
            print(f"\n  [FAIL] {skill_id}")
            for e in errors:
                print(f"       - {e}")
    
    # Check references
    print(f"\n{'='*50}")
    print("Checking Skill ID references...")
    refs = check_skill_references(SKILLS_DIR)
    if refs:
        print("Dangling references:")
        for r in refs:
            print(f"  - {r}")
    else:
        print("  All references valid.")
    
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
