from markitdown import MarkItDown
from pathlib import Path
import sqlite3
import os

class DocPipeline:
    def __init__(self, cbm_bridge):
        self.md = MarkItDown()
        self.bridge = cbm_bridge

    def convert_and_link(self, doc_path, project, repo_root):
        # Convert doc to markdown
        result = self.md.convert(doc_path)
        content = result.text_content
        
        # In a real scenario, we would insert a DOCUMENT node into CBM
        # Since CBM uses its own internal logic to index, we might need to 
        # manually inject into the SQLite database or use a custom tool.
        
        # For now, we'll simulate the linking by creating a DOCUMENT node via Cypher
        # but we need the SQLite path. CBM stores DBs in ~/.codebase-memory/
        
        db_path = os.path.expanduser(f"~/.codebase-memory/{project}.db")
        if not os.path.exists(db_path):
            # Try finding it in the cache dir if it's different
            # CBM sometimes uses different cache dirs. 
            # We'll assume the standard one for now.
            pass

        # We can use the bridge to execute a Cypher query to add the node
        # Note: 'DOCUMENT' is a custom label we are adding.
        
        file_name = Path(doc_path).name
        escaped_content = content.replace("'", "''") # Basic escaping
        
        query = f"CREATE (d:DOCUMENT {{name: '{file_name}', content: '{escaped_content[:1000]}'}}) RETURN d"
        self.bridge.query_graph(project, query)
        
        return content
