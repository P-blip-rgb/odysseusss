"""
Windows Control MCP Server
"""

import sys
from pathlib import Path

from mcp.server import Server

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

server = Server("windows")