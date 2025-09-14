# FastMCP 2.0 Hello World Server 🚀

A comprehensive example of building MCP servers with [FastMCP 2.0](https://gofastmcp.com) - the modern, Pythonic framework for Model Context Protocol servers.

## 🌟 Features

This server demonstrates FastMCP 2.0's key capabilities:

### 🛠️ Tools (Interactive Functions)
- **`say_hello(name)`** - Personalized greetings with timestamps
- **`add_numbers(a, b)`** - Integer addition with logging
- **`multiply_numbers(a, b)`** - Float multiplication with logging  
- **`get_server_status()`** - Comprehensive server information

### 📚 Resources (Data Access)
- **`file://greeting/{name}`** - Dynamic personalized greeting resources
- **`file://info/server`** - Detailed server documentation
- **`file://help/math`** - Mathematical operations guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. **Clone or navigate to this directory:**
   ```bash
   cd /Users/maksymp/home_work/mcp/my_mcp/fastmcp_hello
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```bash
   python server/server.py
   ```

## 🔧 Configuration

### Claude Desktop Integration

**Option 1: Run directly with Python**
```json
{
  "mcpServers": {
    "fastmcp-hello": {
      "command": "python",
      "args": ["server.py"],
      "cwd": "/Users/maksymp/home_work/mcp/my_mcp/fastmcp_hello"
    }
  }
}
```

**Option 2: Run with Docker**
```json
{
  "mcpServers": {
    "fastmcp-hello": {
      "command": "docker",
      "args": ["run", "--rm", "-i", "fastmcp-hello"],
      "cwd": "/Users/maksymp/home_work/mcp/my_mcp/fastmcp_hello"
    }
  }
}
```

### Docker Deployment

**Build the image:**
```bash
cd server
docker build -t fastmcp-hello .
```

**Run with STDIO (for Claude Desktop):**
```bash
docker run --rm -i fastmcp-hello
```

**Run with HTTP (for testing):**
```bash
docker run --rm -p 8000:8000 -e FASTMCP_HTTP=true fastmcp-hello
# Access at http://localhost:8000
```

**Or use Docker Compose:**
```bash
docker-compose up
```

## 💡 Usage Examples

Once connected to an LLM client (like Claude Desktop), you can interact with the server:

### Tool Usage
```
> Say hello to Alice
"Hello, Alice! 👋 Welcome to FastMCP 2.0! (Generated at 2025-01-15 10:30:45)"

> Add 15 and 27
42

> Multiply 3.14 and 2
6.28

> Get server status
{comprehensive server information with capabilities and metadata}
```

### Resource Access
```
> Get the file://greeting/Bob resource
# Personal Greeting for Bob
Welcome to FastMCP 2.0, Bob! 🎉
{personalized content with usage instructions}

> Show me the file://info/server resource
# FastMCP Hello Server Information
{detailed server documentation and capabilities}

> I need help with math operations (file://help/math resource)
# Mathematical Operations Help
{comprehensive guide to available math tools}
```

## 🏗️ Architecture

This server showcases FastMCP 2.0's elegant architecture:

```python
from fastmcp import FastMCP

# Create server instance
mcp = FastMCP("Hello FastMCP 🚀")

# Define tools with simple decorators
@mcp.tool
def my_function(param: str) -> str:
    return f"Result: {param}"

# Define resources with URL patterns
@mcp.resource("data/{id}")
def my_resource(id: str) -> str:
    return f"Resource content for {id}"

# Run the server
mcp.run()
```

## 🧪 Testing

Run the included test script:
```bash
python test_server.py
```

This will verify all tools and resources are working correctly.

## 📖 FastMCP 2.0 Benefits

- **🚀 Fast**: Minimal boilerplate, maximum productivity
- **🍀 Simple**: Just decorate your functions - no complex setup
- **🐍 Pythonic**: Natural Python development experience
- **🔍 Complete**: Full MCP protocol support with modern features
- **🛡️ Type Safe**: Automatic validation from type hints
- **📊 Observable**: Built-in logging and debugging support

## 🔗 Learn More

- **FastMCP Documentation**: [gofastmcp.com](https://gofastmcp.com)
- **MCP Protocol**: [modelcontextprotocol.io](https://modelcontextprotocol.io)
- **FastMCP GitHub**: [github.com/jlowin/fastmcp](https://github.com/jlowin/fastmcp)

## 📝 License

This example is provided as-is for educational and development purposes.

---

**Built with ❤️ using FastMCP 2.0**
