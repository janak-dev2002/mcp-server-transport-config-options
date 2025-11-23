# MCP Server Configuration Options

A FastMCP example project demonstrating different transport configurations for MCP servers. This project includes three separate server implementations showcasing STDIO, HTTP, and SSE (Server-Sent Events) transport modes.

## What's Inside

This project contains three MCP server implementations, each demonstrating a different transport configuration:

### 1. **stdio_mcp.py** - STDIO Transport
Standard input/output transport for local process communication.

**Tools:**
- `greet(name)` - Returns a greeting message from STDIO transport

### 2. **http_mcp.py** - HTTP Transport
HTTP-based transport using Streamable HTTP protocol.

**Tools:**
- `greet(name)` - Returns a personalized greeting
- `add(a, b)` - Adds two numbers together

### 3. **sse_mcp.py** - SSE Transport
Server-Sent Events transport for streaming connections.

**Tools:**
- `greet(name)` - Returns a personalized greeting
- `add(a, b)` - Adds two numbers together

## Running the Servers

### STDIO Server
```bash
uv run stdio_mcp.py
```

### HTTP Server
```bash
uv run http_mcp.py
```
The server will start on `http://localhost:8000` with the MCP endpoint at `/mcp`.

### SSE Server
```bash
uv run sse_mcp.py
```
The server will start on `http://localhost:8000` with the MCP endpoint at `/sse`.

## Connecting to GitHub Copilot

To use these MCP servers with GitHub Copilot in VS Code, you need to configure them based on the transport type.

### Understanding Transport Types

FastMCP supports three transport modes for communication:

#### **1. STDIO Transport** (Standard Input/Output)
- Direct process communication via stdin/stdout
- Best for local, single-client scenarios
- Configuration uses command-line execution

```python
# In stdio_mcp.py
mcp.run()  # Default transport is STDIO
```

**VS Code Configuration:**
```json
{
  "github.copilot.chat.mcp.servers": {
    "my-test-mcp": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "stdio_mcp.py"],
      "cwd": "d:\\Stark_Industry_Workspace\\Testing_And_Experiments\\mcp-related\\python\\mcp-server-config-options"
    }
  }
}
```

#### **2. HTTP Transport** (Recommended for Network Communication)
- Uses **Streamable HTTP** protocol for bidirectional communication
- MCP endpoint is available at `/mcp` path
- Example: `http://localhost:8000/mcp`
- Best for production deployments and multiple concurrent clients

```python
# In http_mcp.py
mcp.run(transport="http", port=8000)
```

**VS Code Configuration:**
```json
{
  "github.copilot.chat.mcp.servers": {
    "my-test-mcp-http": {
      "type": "http",
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

#### **3. SSE Transport** (Server-Sent Events)
- Uses traditional Server-Sent Events for streaming
- MCP endpoint is available at `/sse` path
- Example: `http://localhost:8000/sse`
- Alternative option for streaming connections

```python
# In sse_mcp.py
mcp.run(transport="sse", port=8000)
```

**VS Code Configuration:**
```json
{
  "github.copilot.chat.mcp.servers": {
    "my-test-mcp-sse": {
      "type": "sse",
      "url": "http://localhost:8000/sse"
    }
  }
}
```

### Important Notes

⚠️ **Common Mistakes:**

1. **For HTTP/SSE Transports:** The URL must include the correct endpoint path:
   - ✅ `http://localhost:8000/mcp` (for HTTP transport)
   - ✅ `http://localhost:8000/sse` (for SSE transport)
   - ❌ `http://localhost:8000` (will result in 404 errors)

2. **For STDIO Transport:** 
   - Server must be started by VS Code, not manually
   - Use correct `cwd` (working directory) path
   - Use appropriate path separators for your OS (double backslashes on Windows)

🔑 **Key Point:** The transport type in the Python file must match the configuration in VS Code:
- `stdio_mcp.py` with `mcp.run()` → VS Code config needs `"type": "stdio"`
- `http_mcp.py` with `transport="http"` → VS Code config needs `"type": "http"` and URL ending in `/mcp`
- `sse_mcp.py` with `transport="sse"` → VS Code config needs `"type": "sse"` and URL ending in `/sse`

### Complete Configuration Example

You can configure all three servers simultaneously in your `mcp.json`:

```json
{
  "github.copilot.chat.mcp.servers": {
    "my-test-mcp": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "stdio_mcp.py"],
      "cwd": "d:\\Stark_Industry_Workspace\\Testing_And_Experiments\\mcp-related\\python\\mcp-server-config-options"
    },
    "my-test-mcp-r": {
      "type": "http",
      "url": "http://localhost:8000/mcp"
    },
    "my-test-mcp-r2": {
      "type": "sse",
      "url": "http://localhost:8001/sse"
    }
  }
}
```

**Note:** For HTTP and SSE servers running simultaneously, use different ports (e.g., 8000 and 8001) to avoid conflicts.

### Setup Steps

#### For STDIO Transport (stdio_mcp.py):

1. **Configure VS Code:**
   - Open your `mcp.json` file (or VS Code settings)
   - Add the STDIO server configuration (see above)

2. **Reload VS Code:**
   - Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
   - Type "Reload Window" and press Enter
   - VS Code will automatically start the server when needed

3. **Test the Connection:**
   - Open GitHub Copilot chat
   - Try asking: "Please greet Dev"
   - The response should say "Hello from STdIO, Dev!"

#### For HTTP Transport (http_mcp.py):

1. **Start the MCP Server:**
   ```bash
   uv run http_mcp.py
   ```

2. **Configure VS Code:**
   - Open your `mcp.json` file
   - Add the HTTP server configuration with URL: `http://localhost:8000/mcp`

3. **Reload VS Code:**
   - Press `Ctrl+Shift+P` and select "Reload Window"

4. **Test the Connection:**
   - Open GitHub Copilot chat
   - Try asking: "Please greet Janaka using the HTTP MCP server"
   - Or: "Add 5 and 6"

#### For SSE Transport (sse_mcp.py):

1. **Start the MCP Server:**
   ```bash
   uv run sse_mcp.py
   ```

2. **Configure VS Code:**
   - Open your `mcp.json` file
   - Add the SSE server configuration with URL: `http://localhost:8000/sse`

3. **Reload VS Code:**
   - Press `Ctrl+Shift+P` and select "Reload Window"

4. **Test the Connection:**
   - Open GitHub Copilot chat
   - Try asking: "Please greet someone using the SSE MCP server"

## Troubleshooting

### 404 Not Found Errors (HTTP/SSE)

If you see errors like:
```
404 status connecting to http://localhost:8000/ as SSE: Not Found
```

**Solution:** Make sure your URL includes the correct endpoint path:
- Check the Python file to see which transport is being used
- Update VS Code config to match:
  - `http_mcp.py` with `transport="http"` → URL: `http://localhost:8000/mcp`
  - `sse_mcp.py` with `transport="sse"` → URL: `http://localhost:8000/sse`

### Server Not Running (HTTP/SSE)

If Copilot can't connect to HTTP or SSE servers:
1. Verify the server is running manually: `uv run http_mcp.py` or `uv run sse_mcp.py`
2. Check the terminal shows: `Uvicorn running on http://127.0.0.1:8000`
3. Keep the terminal window open (server must stay running)
4. Ensure no port conflicts if running multiple servers

### STDIO Server Not Working

If the STDIO server doesn't respond:
1. Verify the `cwd` path is correct and uses proper path separators
2. Check that `uv` is available in your system PATH
3. Look for error messages in VS Code's Output panel (select "MCP" from dropdown)
4. Ensure VS Code has been reloaded after configuration changes

### Configuration Not Loading

If changes don't take effect:
1. Save the `mcp.json` file
2. Reload VS Code window (`Ctrl+Shift+P` → "Reload Window")
3. Check for typos in the JSON configuration
4. Verify JSON syntax is valid (no trailing commas, proper quotes)

### Port Already in Use

If you get "Address already in use" errors:
1. Stop any other servers running on port 8000
2. Use different ports for different servers (modify `port=8000` in the Python files)
3. Check running processes: `netstat -ano | findstr :8000` (Windows)

## Technical Details

### Transport Comparison

| Feature | STDIO | HTTP | SSE |
|---------|-------|------|-----|
| Protocol | stdin/stdout | Streamable HTTP | Server-Sent Events |
| Endpoint Path | N/A | `/mcp` | `/sse` |
| Server Management | Auto-started by VS Code | Manual start required | Manual start required |
| Use Case | Local, single client | Production, multiple clients | Alternative streaming |
| Configuration | Command + args | URL | URL |
| Recommendation | ✅ For local development | ✅ For production | Alternative option |

### Why Endpoint Paths Matter (HTTP/SSE)

- FastMCP automatically creates specific routes based on transport type
- HTTP transport serves MCP at `/mcp` to follow Streamable HTTP protocol standards
- SSE transport serves at `/sse` for traditional Server-Sent Events pattern
- The root path `/` returns 404 because it's not configured as an MCP endpoint

### Server Descriptions

Each server has a unique identifier and description:

- **stdio_mcp.py**: "My MCP Server" - Simple STDIO greeting server
- **http_mcp.py**: "My-MCP-Instance" - HTTP server with greeting and addition tools
- **sse_mcp.py**: "My-MCP-Instance" - SSE server with greeting and addition tools

## Project Structure

```
mcp-server-config-options/
├── stdio_mcp.py          # STDIO transport implementation
├── http_mcp.py           # HTTP transport implementation
├── sse_mcp.py            # SSE transport implementation
├── pyproject.toml        # Project dependencies and metadata
├── uv.lock              # Locked dependencies
└── README.md            # This file
```

## Dependencies

- Python >= 3.14
- fastmcp >= 2.13.1
- uv (for package management)

Install dependencies with:
```bash
uv sync
```

## Quick Start Guide

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Choose your transport mode:**
   - For local development: Use STDIO (auto-managed by VS Code)
   - For network access: Use HTTP or SSE (manual server start)

3. **Configure in VS Code:**
   - Edit your `mcp.json` file with the appropriate configuration
   - Reload VS Code window

4. **Test your server:**
   - Ask Copilot to greet someone or perform addition
   - Verify the response matches the expected transport

## Learning Resources

This project demonstrates:
- How to implement multiple transport types in FastMCP
- Proper VS Code MCP configuration for different transports
- Tool creation with `@mcp.tool()` decorator
- Server lifecycle management for different deployment scenarios

## License

This is an example project for learning purposes.

## Contributing

Feel free to experiment with different configurations and extend the tools!