#!/usr/bin/env python
"""Verify all installations are working."""

import sys


def check_installations():
    """Verify all required packages."""
    packages = {
        'torch': 'PyTorch',
        'transformers': 'Hugging Face Transformers',
        'sentence_transformers': 'Sentence Transformers',
        'fastapi': 'FastAPI',
        'streamlit': 'Streamlit',
        'chromadb': 'ChromaDB Client',
        'sqlalchemy': 'SQLAlchemy',
        'pydantic': 'Pydantic',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
    }
    
    print("=" * 60)
    print("✓ INSTALLATION VERIFICATION")
    print("=" * 60)
    
    all_good = True
    installed = []
    missing = []
    
    for package, name in packages.items():
        try:
            __import__(package)
            installed.append(name)
            print(f"  ✅ {name}")
        except ImportError:
            missing.append(name)
            print(f"  ❌ {name} - NOT INSTALLED")
            all_good = False
    
    print("=" * 60)
    print(f"\n📊 Summary:")
    print(f"  ✅ Installed: {len(installed)}/{len(packages)}")
    
    if all_good:
        print(f"\n🎉 All installations successful!")
        print(f"\nYou can now proceed with Week 1 setup!")
        return True
    else:
        print(f"  ⚠️  Missing: {len(missing)}")
        print(f"\n❌ Some packages are missing.")
        print(f"\nRun this command to install all dependencies:")
        print(f"\n  pip install -r requirements.txt\n")
        return False


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    print(f"\n🐍 Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 10:
        print(f"  ✅ Python 3.10+ required")
        return True
    else:
        print(f"  ❌ Python 3.10+ required, got 3.{version.minor}")
        return False


def main():
    """Run all checks."""
    print("\n" + "=" * 60)
    print("🚀 RAG SYSTEM - INSTALLATION VERIFICATION")
    print("=" * 60 + "\n")
    
    # Check Python version
    python_ok = check_python_version()
    
    print()
    
    # Check packages
    packages_ok = check_installations()
    
    print("\n" + "=" * 60)
    if python_ok and packages_ok:
        print("✅ READY TO START WEEK 1!")
        print("=" * 60 + "\n")
        return 0
    else:
        print("⚠️  PLEASE FIX THE ISSUES ABOVE")
        print("=" * 60 + "\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
