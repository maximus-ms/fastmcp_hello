#!/usr/bin/env python3
"""
Comprehensive test suite for FastMCP Hello Server

This script tests all tools and resources to ensure proper functionality.
"""

import asyncio
import json
import sys
from datetime import datetime

# Test configuration
TEST_CONFIG = {
    "verbose": True,
    "test_names": ["Alice", "Bob", "FastMCP User"],
    "test_numbers": [(5, 3), (10, 20), (-5, 15)],
    "test_floats": [(3.14, 2.0), (2.5, 4.0), (1.5, 3.3)]
}

def print_test_header(test_name: str):
    """Print a formatted test header"""
    print(f"\n{'='*60}")
    print(f"🧪 Testing: {test_name}")
    print(f"{'='*60}")

def print_test_result(test_name: str, success: bool, result=None, error=None):
    """Print formatted test results"""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} {test_name}")
    
    if TEST_CONFIG["verbose"]:
        if success and result is not None:
            if isinstance(result, dict):
                print(f"   Result: {json.dumps(result, indent=2)}")
            else:
                print(f"   Result: {result}")
        elif error:
            print(f"   Error: {error}")

async def test_fastmcp_server():
    """Main test function for the FastMCP server"""
    
    print("🚀 FastMCP 2.0 Hello Server Test Suite")
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🔧 Python version: {sys.version}")
    
    try:
        # Import the server
        print("\n📦 Importing server...")
        from server import mcp
        print("✅ Server imported successfully")
        
        # Note: Using direct server testing since fastmcp.testing may not be available
        print("✅ Using direct server testing approach")
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        print("💡 Make sure FastMCP 2.0 is installed: pip install fastmcp>=2.0.0")
        return False
    
    test_results = []
    
    try:
        # Test tools directly by calling the functions
        print("\n🔧 Testing tools directly...")
        
        # Test 1: say_hello tool
        print_test_header("say_hello Tool")
        
        for name in TEST_CONFIG["test_names"]:
            try:
                # Import the original function directly from server
                from server import say_hello
                result = say_hello(name)
                success = isinstance(result, str) and name in result and "Hello" in result
                test_results.append(success)
                print_test_result(f"say_hello('{name}')", success, result)
            except Exception as e:
                test_results.append(False)
                print_test_result(f"say_hello('{name}')", False, error=str(e))
        
        # Test default parameter
        try:
            from server import say_hello
            result = say_hello()
            success = isinstance(result, str) and "World" in result
            test_results.append(success)
            print_test_result("say_hello() [default]", success, result)
        except Exception as e:
            test_results.append(False)
            print_test_result("say_hello() [default]", False, error=str(e))
        
        # Test 2: add_numbers tool
        print_test_header("add_numbers Tool")
        
        for a, b in TEST_CONFIG["test_numbers"]:
            try:
                from server import add_numbers
                result = add_numbers(a, b)
                expected = a + b
                success = result == expected
                test_results.append(success)
                print_test_result(f"add_numbers({a}, {b}) = {expected}", success, result)
            except Exception as e:
                test_results.append(False)
                print_test_result(f"add_numbers({a}, {b})", False, error=str(e))
        
        # Test 3: multiply_numbers tool
        print_test_header("multiply_numbers Tool")
        
        for a, b in TEST_CONFIG["test_floats"]:
            try:
                from server import multiply_numbers
                result = multiply_numbers(a, b)
                expected = a * b
                success = abs(result - expected) < 0.0001  # Float comparison with tolerance
                test_results.append(success)
                print_test_result(f"multiply_numbers({a}, {b}) = {expected:.4f}", success, f"{result:.4f}")
            except Exception as e:
                test_results.append(False)
                print_test_result(f"multiply_numbers({a}, {b})", False, error=str(e))
        
        # Test 4: get_server_status tool
        print_test_header("get_server_status Tool")
        
        try:
            from server import get_server_status
            result = get_server_status()
            success = (isinstance(result, dict) and 
                      "server_name" in result and 
                      "framework" in result and
                      "capabilities" in result)
            test_results.append(success)
            print_test_result("get_server_status()", success, result)
        except Exception as e:
            test_results.append(False)
            print_test_result("get_server_status()", False, error=str(e))
        
        # Test 5: Resources
        print_test_header("Resources")
        
        # Test greeting resource
        for name in ["TestUser", "Alice"]:
            try:
                from server import greeting_resource
                result = greeting_resource(name)
                success = isinstance(result, str) and name in result and "#" in result
                test_results.append(success)
                print_test_result(f"Resource: greeting_resource('{name}')", success, f"Length: {len(result)} chars")
            except Exception as e:
                test_results.append(False)
                print_test_result(f"Resource: greeting_resource('{name}')", False, error=str(e))
        
        # Test server info resource
        try:
            from server import server_info_resource
            result = server_info_resource()
            success = isinstance(result, str) and "FastMCP" in result and "Tools" in result
            test_results.append(success)
            print_test_result("Resource: server_info_resource()", success, f"Length: {len(result)} chars")
        except Exception as e:
            test_results.append(False)
            print_test_result("Resource: server_info_resource()", False, error=str(e))
        
        # Test math help resource
        try:
            from server import math_help_resource
            result = math_help_resource()
            success = isinstance(result, str) and "Mathematical" in result and "add_numbers" in result
            test_results.append(success)
            print_test_result("Resource: math_help_resource()", success, f"Length: {len(result)} chars")
        except Exception as e:
            test_results.append(False)
            print_test_result("Resource: math_help_resource()", False, error=str(e))
    
    except Exception as e:
        print(f"❌ Test session failed: {e}")
        return False
    
    # Print summary
    print_test_header("Test Summary")
    
    total_tests = len(test_results)
    passed_tests = sum(test_results)
    failed_tests = total_tests - passed_tests
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"📊 Total Tests: {total_tests}")
    print(f"✅ Passed: {passed_tests}")
    print(f"❌ Failed: {failed_tests}")
    print(f"📈 Success Rate: {success_rate:.1f}%")
    
    if failed_tests == 0:
        print("\n🎉 All tests passed! FastMCP server is working perfectly!")
        return True
    else:
        print(f"\n⚠️  {failed_tests} test(s) failed. Please check the server implementation.")
        return False

def main():
    """Main entry point"""
    try:
        success = asyncio.run(test_fastmcp_server())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⏹️  Tests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n💥 Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()