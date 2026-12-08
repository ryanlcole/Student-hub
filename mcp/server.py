"""Read-only local MCP for explicitly shared Student Hub snapshots."""
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from library import Library

mcp = FastMCP("Student Hub Source Library")
def lib():
    path = os.environ.get("STUDENT_HUB_SOURCES")
    if not path:
        raise ValueError("Set STUDENT_HUB_SOURCES to a private exported JSON file.")
    return Library(Path(path))

@mcp.tool()
def list_sources(course: str = "") -> list[dict]:
    """List enabled, permission-declared sources; course filtering is disabled in demo v2."""
    return lib().list_sources(course)

@mcp.tool()
def search_sources(query: str, course: str = "", limit: int = 5) -> list[dict]:
    """Find literal query matches in permitted text, with source and section citations."""
    return lib().search(query, course, limit)

@mcp.tool()
def read_section(source_id: str, offset: int = 0, length: int = 1200) -> dict:
    """Read a bounded passage from a permitted source by character offset."""
    return lib().read(source_id, offset, length)

@mcp.tool()
def get_citation(source_id: str) -> dict:
    """Return student-supplied bibliographic metadata, not independently verified."""
    return lib().citation(source_id)

@mcp.tool()
def check_license(source_id: str) -> dict:
    """Report student-declared permission, not a publisher license verification."""
    return lib().permission(source_id)

@mcp.tool()
def get_course_sources(course: str) -> list[dict]:
    """Compatibility endpoint; course metadata is excluded in demo v2."""
    return lib().list_sources(course)

@mcp.tool()
def list_ksas(course: str = "") -> list[dict]:
    """Compatibility endpoint; KSA export is disabled in demo v2."""
    return lib().ksas(course)

if __name__ == "__main__":
    mcp.run(transport="stdio")
