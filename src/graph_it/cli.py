import click
import os
import sys
from .mcp.server import mcp

@click.group()
def cli():
    """Graph-It OSS v1 CLI"""
    pass

@cli.command()
@click.option("--allowed-paths", help="Comma-separated list of allowed paths")
@click.option("--port", default=8000, help="Port to run the server on")
def serve(allowed_paths, port):
    """Run the MCP server"""
    if allowed_paths:
        os.environ["CBM_ALLOWED_ROOT"] = allowed_paths.split(",")[0] # Simple path guard
    
    # FastMCP run
    mcp.run()

if __name__ == "__main__":
    cli()
