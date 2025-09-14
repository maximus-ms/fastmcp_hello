from fastmcp import FastMCP
import sys
import os

# With --network host, Docker container can use localhost
server_url = "http://localhost:8000/sse"

if os.path.exists('/.dockerenv'):
    print(f"🐳 Running in Docker with host network - connecting to {server_url}", file=sys.stderr)
else:
    print(f"🖥️ Running on host - connecting to {server_url}", file=sys.stderr)

# Create a proxy to a remote server
proxy = FastMCP.as_proxy(
    server_url,
    name="Remote Server Proxy"
)

if __name__ == "__main__":
    print("🚀 Starting FastMCP 2.0 Hello Proxy STDIO <-> HTTP...", file=sys.stderr)
    proxy.run()  # Runs via STDIO for Claude Desktop