#!/usr/bin/env python3
"""
Dependency Version Checker for Farmer's Wallet
Checks if installed packages match requirements.txt and notifies of updates
"""

import subprocess
import sys
from packaging import version

def check_dependencies():
    """Check if installed packages match requirements.txt"""
    print("🔍 Checking dependencies...")
    
    try:
        # Read requirements.txt
        with open('requirements.txt', 'r') as f:
            requirements = f.readlines()
        
        mismatches = []
        warnings = []
        
        for req in requirements:
            req = req.strip()
            if not req or req.startswith('#'):
                continue
            
            # Parse package name and version
            if '==' in req:
                pkg_name, required_version = req.split('==')
                pkg_name = pkg_name.strip()
                required_version = required_version.strip()
                
                try:
                    # Get installed version
                    result = subprocess.run(
                        ['pip3', 'show', pkg_name],
                        capture_output=True,
                        text=True
                    )
                    
                    if result.returncode == 0:
                        for line in result.stdout.split('\n'):
                            if line.startswith('Version:'):
                                installed_version = line.split(':')[1].strip()
                                
                                if installed_version != required_version:
                                    try:
                                        if version.parse(installed_version) > version.parse(required_version):
                                            warnings.append(
                                                f"⚠️  {pkg_name}: installed {installed_version} > required {required_version} (newer)"
                                            )
                                        else:
                                            mismatches.append(
                                                f"❌ {pkg_name}: installed {installed_version} != required {required_version}"
                                            )
                                    except:
                                        mismatches.append(
                                            f"❌ {pkg_name}: installed {installed_version} != required {required_version}"
                                        )
                                break
                    else:
                        mismatches.append(f"❌ {pkg_name} is not installed")
                        
                except Exception as e:
                    print(f"Error checking {pkg_name}: {e}")
        
        # Print results
        if not mismatches and not warnings:
            print("✅ All dependencies match requirements.txt!")
            return True
        
        if warnings:
            print("\n⚠️  WARNINGS (newer versions installed):")
            for w in warnings:
                print(f"   {w}")
            print("\n   These might work fine, but test thoroughly.")
        
        if mismatches:
            print("\n❌ MISMATCHES FOUND:")
            for m in mismatches:
                print(f"   {m}")
            print("\n   Run: pip3 install -r requirements.txt")
            return False
        
        return True
        
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        print("   Run: pip3 freeze > requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = check_dependencies()
    sys.exit(0 if success else 1)
