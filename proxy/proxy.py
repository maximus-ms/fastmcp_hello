from fastmcp import FastMCP
import sys
import os
import argparse

def get_server_url():
    """Get server URL from command line args, environment, or default"""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='FastMCP Proxy')
    parser.add_argument('--server-url', 
                       help='FastMCP server URL (e.g., http://localhost:8000/sse)')
    args, _ = parser.parse_known_args()
    
    # Priority: 1. Command line arg, 2. Environment variable, 3. Default
    server_url = (
        args.server_url or 
        os.environ.get('FASTMCP_SERVER_URL') or 
        "http://localhost:8000/sse"
    )
    
    return server_url

if __name__ == "__main__":
    server_url = get_server_url()
    
    if os.path.exists('/.dockerenv'):
        print(f"🐳 Running in Docker with host network - connecting to {server_url}", file=sys.stderr)
    else:
        print(f"🖥️ Running on host - connecting to {server_url}", file=sys.stderr)
    
    # Create a proxy to a remote server
    proxy = FastMCP.as_proxy(
        server_url,
        name="Remote Server Proxy"
    )
    
    print("🚀 Starting FastMCP 2.0 Hello Proxy STDIO <-> HTTP...", file=sys.stderr)
    proxy.run()  # Runs via STDIO for Claude Desktop