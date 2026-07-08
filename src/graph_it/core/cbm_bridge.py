import subprocess
import json
import os
import shutil
from pathlib import Path

class CBMBridge:
    def __init__(self, binary_path=None):
        if binary_path is None:
            # 1. First check if it is in the system PATH
            binary_path = shutil.which("codebase-memory-mcp")
            
            # 2. If not found, check platform-specific default installations
            if not binary_path:
                if os.name == "nt":  # Windows
                    local_app_data = os.environ.get("LOCALAPPDATA", "")
                    win_path = os.path.join(local_app_data, "Programs", "codebase-memory-mcp", "codebase-memory-mcp.exe")
                    if os.path.exists(win_path):
                        binary_path = win_path
                else:  # macOS / Linux
                    unix_path = os.path.expanduser("~/.local/bin/codebase-memory-mcp")
                    if os.path.exists(unix_path):
                        binary_path = unix_path
            
            # 3. Fallback to default name if still not resolved
            if not binary_path:
                binary_path = "codebase-memory-mcp"

        self.binary_path = binary_path
        self.process = None

    def start(self):
        self.process = subprocess.Popen(
            [self.binary_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )

    def stop(self):
        if self.process:
            self.process.terminate()
            self.process = None

    def call_tool(self, tool_name, arguments):
        if not self.process:
            self.start()
        
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": arguments
            }
        }
        
        self.process.stdin.write(json.dumps(request) + "\n")
        self.process.stdin.flush()
        
        line = self.process.stdout.readline()
        if not line:
            return {"error": "No response from binary"}
        
        response = json.loads(line)
        return response.get("result", response.get("error", {}))

    def query_graph(self, project, query):
        return self.call_tool("query_graph", {"project": project, "query": query})

    def search_graph(self, project, query):
        return self.call_tool("search_graph", {"project": project, "query": query})
