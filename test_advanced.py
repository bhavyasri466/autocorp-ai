"""
Test Suite for Advanced Features
"""

def test_imports():
    print("🔍 Testing imports...")
    try:
        import config
        import personality
        import memory_system
        import analytics
        import ensemble
        print("✅ All imports successful!")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    print("\n🔍 Testing config...")
    from config import config
    print(f"  API Key: {'✅ Set' if config.GROQ_API_KEY else '❌ Missing'}")
    return bool(config.GROQ_API_KEY)

def test_personality():
    print("\n🔍 Testing personality...")
    from personality import personality
    agents = personality.get_all_agents()
    print(f"  Found {len(agents)} personality types")
    return True

def test_memory():
    print("\n🔍 Testing memory...")
    from memory_system import memory_system
    memory_system.add_project({"request": "Test", "output": "Test output"})
    stats = memory_system.get_statistics()
    print(f"  Total projects: {stats['total_projects']}")
    return True

def run_all_tests():
    print("=" * 60)
    print("🚀 AutoCorp AI - Advanced Test Suite")
    print("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("Config", test_config),
        ("Personality", test_personality),
        ("Memory", test_memory)
    ]
    
    for name, test_func in tests:
        try:
            test_func()
        except Exception as e:
            print(f"❌ {name} test failed: {e}")

if __name__ == "__main__":
    run_all_tests()