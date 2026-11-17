from mcp.server.mcpserver import MCPServer
from rag import build_service


limit = 3
threshold = 0.7

mcp = MCPServer("troubleshooting-guide")

s = build_service()

@mcp.tool()
def search_documents(query: str) -> str:
    """Search the computer troubleshooting guide.
    Use this for questions about computer problems (power, screen, keyboard, wifi).
    Send a short search query about one topic.
    Returns numbered text chunks like [1], [2], to cite in the answer
    """
    chunks, _ = s.embed_quest(query, limit, threshold)
    if chunks:
        return s.make_str(chunks)
    return "No relevant documents found."
    


if __name__ == "__main__":
    mcp.run(transport= "streamable-http", host= "127.0.0.1", port=8001, json_response=True)
