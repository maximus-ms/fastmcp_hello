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
import sys
import os

# Create FastMCP server instance
mcp = FastMCP("Hello FastMCP 🚀")
print_dst = sys.stderr if os.environ.get('FASTMCP_HTTP', 'false').lower() == 'false' else sys.stdout

@mcp.tool
def say_hello(name: str = "World") -> str:
    """Say hello to someone with a personalized greeting
    
    Args:
        name: The name to greet (defaults to "World")
    
    Returns:
        A friendly greeting message with timestamp
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Saying hello to {name} at {timestamp}", file=print_dst)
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
    # Log to stderr to avoid breaking JSON-RPC in STDIO mode
    import sys
    print(f"Adding {a} + {b} = {result}", file=print_dst)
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
    # Log to stderr to avoid breaking JSON-RPC in STDIO mode
    import sys
    print(f"Multiplying {a} x {b} = {result}", file=print_dst)
    return result

@mcp.tool
def get_server_status() -> dict:
    """Get comprehensive server status and information
    
    Returns:
        Dictionary containing server status, capabilities, and metadata
    """
    print(f"Getting server status at {datetime.now().isoformat()}", file=print_dst)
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
    print(f"Generating greeting resource for {name} at {datetime.now().isoformat()}", file=print_dst)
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
    print(f"Generating server info resource at {datetime.now().isoformat()}", file=print_dst)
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
    print(f"Generating math help resource at {datetime.now().isoformat()}", file=print_dst)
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
    import os
    
    def signal_handler(sig, frame):
        """Handle Ctrl+C gracefully"""
        try:
            # Always print shutdown messages to stderr to avoid breaking JSON-RPC
            print("\n🛑 Server shutdown requested by user", file=print_dst)
            print("✅ FastMCP Hello Server stopped gracefully", file=print_dst)
            print("👋 Goodbye!", file=print_dst)
        except:
            pass  # Ignore if stderr is closed
        sys.exit(0)
    
    # Register signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    # Check if running in Docker
    in_docker = os.path.exists('/.dockerenv') or os.environ.get('DOCKER_CONTAINER', False)
    
    # Only print startup messages to stderr when not in STDIO mode
    use_http = os.environ.get('FASTMCP_HTTP', 'false').lower() == 'true'
    
    if use_http:
        print("🚀 Starting FastMCP 2.0 Hello Server...", file=print_dst)
        print("📖 Server: Hello FastMCP", file=print_dst)
        print("🔧 Framework: FastMCP 2.0", file=print_dst)
        print("📚 Docs: https://gofastmcp.com", file=print_dst)
        if in_docker:
            print("🐳 Running in Docker container", file=print_dst)
        print("=" * 50, file=print_dst)
        print("💡 Press Ctrl+C to stop the server", file=print_dst)
        print()
    else:
        # In STDIO mode, only log to stderr to avoid breaking JSON-RPC
        import sys
        print("🚀 Starting FastMCP 2.0 Hello Server (STDIO mode)...", file=print_dst)
        if in_docker:
            print("🐳 Running in Docker container", file=print_dst)
    
    try:
        # Run the server with HTTP transport
        # Check if we should use HTTP mode
        use_http = os.environ.get('FASTMCP_HTTP', 'false').lower() == 'true'
        port = int(os.environ.get('FASTMCP_PORT', '8000'))
        
        if use_http:
            print(f"🌐 Starting HTTP server on port {port}", file=print_dst)
            mcp.run(transport="sse", port=port, host="0.0.0.0")
        else:
            # In STDIO mode, log to stderr only
            print("📡 Starting STDIO server", file=print_dst)
            mcp.run()
    except KeyboardInterrupt:
        # This should be handled by the signal handler above
        pass
    except Exception as e:
        try:
            # Always print errors to stderr
            print(f"\n❌ Server error: {e}", file=print_dst)
            print("💡 Check the logs above for more details", file=print_dst)
        except:
            pass  # Ignore if stderr is closed