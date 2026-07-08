from fastmcp import FastMCP
from ..core.cbm_bridge import CBMBridge
from ..core.doc_pipeline import DocPipeline
from ..core.memory_layer import MemoryLayer
import asyncio
import os

mcp = FastMCP("Graph-It OSS v1")
bridge = CBMBridge()
doc_pipeline = DocPipeline(bridge)
memory = MemoryLayer()

@mcp.tool()
def index_repository(repo_path: str, project: str = None):
    """Index a repository into the knowledge graph."""
    args = {"repo_path": repo_path}
    if project:
        args["name"] = project
    return bridge.call_tool("index_repository", args)

@mcp.tool()
def search_graph(project: str, query: str):
    """Search the code knowledge graph."""
    return bridge.search_graph(project, query)

@mcp.tool()
def slice_subgraph(project: str, qualified_name: str, depth: int = 3):
    """Targeted Subgraph Traversal (N-hop BFS/DFS)."""
    return bridge.call_tool("slice_subgraph", {"project": project, "qualified_name": qualified_name, "depth": depth})

@mcp.tool()
def trace_bidirectional(project: str, function_name: str, depth: int = 3):
    """Bidirectional Call & Dependency Tracing."""
    return bridge.call_tool("trace_bidirectional", {"project": project, "function_name": function_name, "depth": depth})

@mcp.tool()
def find_symbol_exact(project: str, name: str, file_path: str = None, line_number: int = None):
    """Aho-Corasick Symbol Matching (Exact)."""
    args = {"project": project, "name": name}
    if file_path:
        args["file_path"] = file_path
    if line_number:
        args["line_number"] = line_number
    return bridge.call_tool("find_symbol_exact", args)

@mcp.tool()
def list_projects():
    """List all indexed projects."""
    return bridge.call_tool("list_projects", {})

@mcp.tool()
def get_architecture(project: str, path: str = None):
    """Get high-level architecture overview."""
    args = {"project": project}
    if path:
        args["path"] = path
    return bridge.call_tool("get_architecture", args)

@mcp.tool()
async def ingest_document(project: str, doc_path: str, repo_root: str):
    """Convert PDFs/Docs to Markdown and link to AST nodes."""
    content = doc_pipeline.convert_and_link(doc_path, project, repo_root)
    return {"status": "success", "content_preview": content[:200]}

@mcp.tool()
async def record_decision(project: str, decision: str):
    """Record architectural decisions in cognitive memory."""
    await memory.record_decision(project, decision)
    return {"status": "recorded"}

@mcp.tool()
async def query_memory(project: str, query: str):
    """Query cognitive memory for historical context."""
    results = await memory.query_context(project, query)
    return {"results": results}

if __name__ == "__main__":
    mcp.run()
