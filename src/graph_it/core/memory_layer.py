import cognee
import asyncio
import os

class MemoryLayer:
    def __init__(self):
        # Cognee initialization
        pass

    async def record_decision(self, project, decision):
        # Use cognee to record architectural decisions
        await cognee.add(decision, dataset_name=project)
        await cognee.cognify()

    async def query_context(self, project, query):
        # Use cognee to query context
        results = await cognee.search(query, dataset_name=project)
        return results
