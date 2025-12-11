#!/usr/bin/env python3
"""
Verify that all data files referenced in notebooks are accessible via paths.py
"""
import sys
from pathlib import Path

# Add scripts to path
script_path = Path(__file__).parent
sys.path.insert(0, str(script_path))

from paths import PATHS, find_file, load_data

def verify_all_paths():
    print("\n" + "="*70)
    print("VERIFYING GLOBAL ANALYSIS NOTEBOOK DATA PATHS")
    print("="*70 + "\n")
    
    found = []
    missing = []
    
    for key, rel_path in sorted(PATHS.items()):
        full_path = find_file(rel_path)
        if full_path and full_path.exists():
            found.append((key, str(full_path)))
            print(f"✓ {key:40} → {full_path.name}")
        else:
            missing.append((key, rel_path))
            print(f"✗ {key:40} NOT FOUND ({rel_path})")
    
    print("\n" + "="*70)
    print(f"SUMMARY: {len(found)} found, {len(missing)} missing")
    print("="*70)
    
    if missing:
        print("\nMISSING FILES:")
        for key, rel_path in missing:
            print(f"  - {key}: {rel_path}")
        return False
    
    print("\n✓ All paths verified successfully!")
    return True


def test_load_functions():
    print("\n" + "="*70)
    print("TESTING KEY FILE ACCESSIBILITY")
    print("="*70 + "\n")
    
    test_keys = [
        'snapshot_cleaned',
        'gdp_cleaned',
        'global_classification_refined',
        'global_suicide_timeseries',
        'pca_components_health',
        'country_groups',
    ]
    
    success = 0
    failed = 0
    
    for key in test_keys:
        try:
            if key not in PATHS:
                raise KeyError(f"Unknown key: {key}")
            rel_path = PATHS[key]
            file_path = find_file(rel_path)
            if file_path and file_path.exists():
                print(f"✓ {key:40} accessible ({file_path})")
                success += 1
            else:
                print(f"✗ {key:40} NOT FOUND ({rel_path})")
                failed += 1
        except (FileNotFoundError, KeyError) as e:
            print(f"✗ {key:40} ERROR: {str(e)[:50]}")
            failed += 1
    
    print(f"\n{success} accessible, {failed} missing")
    return failed == 0


if __name__ == '__main__':
    paths_ok = verify_all_paths()
    load_ok = test_load_functions()
    
    if paths_ok and load_ok:
        print("\n" + "="*70)
        print("✓ ALL CHECKS PASSED - Notebooks should run without path issues")
        print("="*70)
        sys.exit(0)
    else:
        print("\n" + "="*70)
        print("✗ SOME CHECKS FAILED - See above for details")
        print("="*70)
        sys.exit(1)
