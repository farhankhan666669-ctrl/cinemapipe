#!/usr/bin/env python3
"""
CinemaPipe Pro - Local Testing Script
Tests individual components without requiring full cloud infrastructure
"""

import json
import os
import sys
from pathlib import Path

# Add app directory to path
sys.path.insert(0, 'app')

from director import parse_screenplay
from assembler import assemble_film

def test_director():
    """Test the screenplay generation and scene parsing"""
    print("🧪 Testing Director Module...")
    
    # Sample screenplay text
    sample_text = """
    SCENE 1: EXT. CYBERPUNK CITY - DAY
    
    A monk in flowing robes walks through a gray, desolate cityscape. 
    "I must find the last color," he whispers.
    
    SCENE 2: INT. TEMPLE - NIGHT
    
    The monk discovers a small vial glowing with golden light.
    "Finally," he breathes, "hope remains."
    """
    
    try:
        # Parse the screenplay
        scene_count = parse_screenplay(sample_text)
        print(f"✅ Successfully parsed {scene_count} scenes")
        
        # Check if scene files were created
        scene_dir = Path("scenes")
        scene_files = list(scene_dir.glob("scene_*.json"))
        print(f"✅ Created {len(scene_files)} scene files")
        
        for scene_file in scene_files:
            with open(scene_file) as f:
                scene_data = json.load(f)
                print(f"   - {scene_file.name}: {scene_data.get('image_prompt', 'N/A')[:50]}...")
        
        return True
    except Exception as e:
        print(f"❌ Director test failed: {e}")
        return False

def test_project_config():
    """Test project configuration loading"""
    print("\n🧪 Testing Project Configuration...")
    
    try:
        with open("project.json") as f:
            config = json.load(f)
        
        required_fields = ["story", "duration", "genre", "language"]
        for field in required_fields:
            if field not in config:
                print(f"❌ Missing required field: {field}")
                return False
        
        print(f"✅ Project config loaded successfully")
        print(f"   Story: {config['story'][:50]}...")
        print(f"   Genre: {config['genre']}")
        print(f"   Duration: {config['duration']} minutes")
        
        return True
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_status_tracking():
    """Test progress status tracking"""
    print("\n🧪 Testing Status Tracking...")
    
    try:
        with open(".status") as f:
            status = json.load(f)
        
        required_fields = ["current_scene", "completed", "logs"]
        for field in required_fields:
            if field not in status:
                print(f"❌ Missing required field: {field}")
                return False
        
        print(f"✅ Status tracking working")
        print(f"   Current scene: {status['current_scene']}")
        print(f"   Completed scenes: {len(status['completed'])}")
        print(f"   Total logs: {len(status['logs'])}")
        
        return True
    except Exception as e:
        print(f"❌ Status tracking test failed: {e}")
        return False

def test_file_structure():
    """Test that all required files exist"""
    print("\n🧪 Testing File Structure...")
    
    required_files = [
        "app/director.py",
        "app/assembler.py", 
        "app/comet_wrapper.py",
        "ui/index.html",
        "project.json",
        ".status",
        ".github/workflows/film.yml"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    else:
        print(f"✅ All required files present")
        return True

def test_dependencies():
    """Test if required Python packages can be imported"""
    print("\n🧪 Testing Dependencies...")
    
    dependencies = [
        ("json", "Built-in JSON module"),
        ("os", "Built-in OS module"),
        ("pathlib", "Built-in pathlib module"),
    ]
    
    optional_deps = [
        ("ffmpeg", "FFmpeg Python bindings (for video assembly)"),
    ]
    
    all_good = True
    
    # Test required dependencies
    for dep_name, description in dependencies:
        try:
            __import__(dep_name)
            print(f"✅ {dep_name}: {description}")
        except ImportError:
            print(f"❌ {dep_name}: {description} - FAILED")
            all_good = False
    
    # Test optional dependencies
    for dep_name, description in optional_deps:
        try:
            __import__(dep_name)
            print(f"✅ {dep_name}: {description}")
        except ImportError:
            print(f"⚠️  {dep_name}: {description} - Not available (optional)")
    
    return all_good

def run_all_tests():
    """Run all available tests"""
    print("🎬 CinemaPipe Pro - Local Test Suite")
    print("====================================")
    print("")
    
    tests = [
        ("File Structure", test_file_structure),
        ("Dependencies", test_dependencies),
        ("Project Config", test_project_config),
        ("Status Tracking", test_status_tracking),
        ("Director Module", test_director),
    ]
    
    results = {}
    for test_name, test_func in tests:
        results[test_name] = test_func()
    
    print("\n📊 Test Results Summary")
    print("=======================")
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! CinemaPipe Pro is ready for deployment.")
        print("\nTo start using CinemaPipe Pro:")
        print("1. Set up GitHub repository and push code")
        print("2. Configure GitHub Actions secrets")
        print("3. Enable GitHub Pages")
        print("4. Edit project.json and push to start production!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix issues before deployment.")
    
    return passed == total

if __name__ == "__main__":
    run_all_tests()