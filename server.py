#!/usr/bin/env python3
"""
FastMCP 2.0 Hello World Server

A comprehensive example demonstrating FastMCP 2.0 capabilities:
- Tools for function execution
- Resources for data access
- Clean, Pythonic code
"""

from fastmcp import FastMCP
from datetime import datetime
import json

# Create FastMCP server instance
mcp = FastMCP("Hello FastMCP 🚀")

@mcp.tool
def say_hello(name: str = "World") -> str:
    """Say hello to someone with a personalized greeting
    
    Args:
        name: The name to greet (defaults to "World")
    
    Returns:
        A friendly greeting message with timestamp
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello, {name}! 👋 Welcome to FastMCP 2.0! (Generated at {timestamp})"

@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together
    
    Args:
        a: First number to add
        b: Second number to add
    
    Returns:
        The sum of the two numbers
    """
    result = a + b
    print(f"Adding {a} + {b} = {result}")
    return result

@mcp.tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers together
    
    Args:
        a: First number to multiply
        b: Second number to multiply
    
    Returns:
        The product of the two numbers
    """
    result = a * b
    print(f"Multiplying {a} x {b} = {result}")
    return result

@mcp.tool
def get_server_status() -> dict:
    """Get comprehensive server status and information
    
    Returns:
        Dictionary containing server status, capabilities, and metadata
    """
    return {
        "server_name": "Hello FastMCP Server",
        "framework": "FastMCP 2.0",
        "version": "1.0.0",
        "status": "running",
        "timestamp": datetime.now().isoformat(),
        "capabilities": {
            "tools": ["say_hello", "add_numbers", "multiply_numbers", "get_server_status"],
            "resources": ["file://greeting/{name}", "file://info/server", "file://help/math"],
            "features": ["real-time responses", "type validation", "comprehensive logging"]
        },
        "description": "A demonstration server showcasing FastMCP 2.0 simplicity and power",
        "documentation": "https://gofastmcp.com"
    }

@mcp.resource("file://greeting/{name}")
def greeting_resource(name: str) -> str:
    """Generate a personalized greeting resource
    
    Args:
        name: The name to create a greeting for
    
    Returns:
        Markdown formatted greeting resource
    """
    return f"""# Personal Greeting for {name}

Welcome to FastMCP 2.0, {name}! 🎉

## About This Resource
This is a dynamic resource generated specifically for you. FastMCP makes it incredibly easy to create both tools (for actions) and resources (for data) that LLMs can use.

## What You Can Do
- Use the `say_hello` tool for interactive greetings
- Perform calculations with `add_numbers` and `multiply_numbers`
- Check server status with `get_server_status`

## FastMCP Benefits
- **🚀 Fast**: Minimal boilerplate, maximum productivity
- **🍀 Simple**: Just decorate functions with `@mcp.tool` or `@mcp.resource`
- **🐍 Pythonic**: Natural Python development experience
- **🔍 Complete**: Full MCP protocol support

Generated at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

@mcp.resource("file://info/server")
def server_info_resource() -> str:
    """Provide detailed server information as a resource
    
    Returns:
        Markdown formatted server information
    """
    return """# FastMCP Hello Server Information

## Overview
This server demonstrates the power and simplicity of FastMCP 2.0, the modern framework for building MCP (Model Context Protocol) servers.

## Available Tools
1. **say_hello(name)** - Generate personalized greetings
2. **add_numbers(a, b)** - Add two integers
3. **multiply_numbers(a, b)** - Multiply two numbers (supports floats)
4. **get_server_status()** - Get comprehensive server information

## Available Resources
1. **greeting/{name}** - Personalized greeting for any name
2. **server-info** - This information page
3. **math-help** - Mathematical operation guidance

## FastMCP 2.0 Features Demonstrated
- Simple function decoration with `@mcp.tool`
- Dynamic resources with `@mcp.resource`
- Type hints for automatic validation
- Clean, readable Python code
- Comprehensive documentation

## Learn More
Visit [FastMCP Documentation](https://gofastmcp.com) for complete guides and examples.
"""

@mcp.resource("file://help/math")
def math_help_resource() -> str:
    """Provide mathematical operation help
    
    Returns:
        Markdown formatted math help guide
    """
    return """# Mathematical Operations Help

## Available Math Tools

### Addition: `add_numbers(a, b)`
- **Purpose**: Add two integers together
- **Parameters**: 
  - `a` (int): First number
  - `b` (int): Second number
- **Returns**: Integer sum
- **Example**: `add_numbers(5, 3)` → `8`

### Multiplication: `multiply_numbers(a, b)`
- **Purpose**: Multiply two numbers together
- **Parameters**: 
  - `a` (float): First number
  - `b` (float): Second number
- **Returns**: Float product
- **Example**: `multiply_numbers(2.5, 4)` → `10.0`

## Usage Tips
1. Both tools provide console logging for debugging
2. Type validation is automatic thanks to FastMCP
3. Results are returned immediately
4. All operations are logged with timestamps

## Need More Math Operations?
This server can easily be extended with more mathematical functions:
- Subtraction, division, power operations
- Trigonometric functions
- Statistical calculations
- And much more!

Simply add new functions decorated with `@mcp.tool` to expand capabilities.
"""


if __name__ == "__main__":
    import sys
    import signal
    
    def signal_handler(sig, frame):
        """Handle Ctrl+C gracefully"""
        try:
            print("\n")
            print("🛑 Server shutdown requested by user")
            print("✅ FastMCP Hello Server stopped gracefully")
            print("👋 Goodbye!")
        except:
            pass  # Ignore if stdout is closed
        sys.exit(0)
    
    # Register signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    print("🚀 Starting FastMCP 2.0 Hello Server...")
    print("📖 Server: Hello FastMCP")
    print("🔧 Framework: FastMCP 2.0")
    print("📚 Docs: https://gofastmcp.com")
    print("=" * 50)
    print("💡 Press Ctrl+C to stop the server")
    print()
    
    try:
        # Run the server
        mcp.run()
    except KeyboardInterrupt:
        # This should be handled by the signal handler above
        pass
    except Exception as e:
        try:
            print(f"\n❌ Server error: {e}")
            print("💡 Check the logs above for more details")
        except:
            pass  # Ignore if stdout is closed