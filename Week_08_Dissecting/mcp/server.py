"""Local MCP server exposing one read-only tool over stdin/stdout."""

import json
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
PROTOCOL_VERSION = "2025-11-25"
TOOL = {
    "name": "list_weeks",
    "description": "List the coursework week directories at the repository root.",
    "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
}


def response(request):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0" or not isinstance(request.get("method"), str):
        return {"id": None, "error": {"code": -32600, "message": "Invalid request"}}
    if "id" not in request:  # MCP notifications have no response.
        return None

    reply = {"id": request["id"]}
    method = request["method"]
    params = request.get("params", {})
    if method == "initialize":
        result = {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "coursework", "version": "1.0.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        if not isinstance(params, dict) or params.get("name") != TOOL["name"] or params.get("arguments", {}) != {}:
            return {**reply, "error": {"code": -32602, "message": "Expected list_weeks with no arguments"}}
        weeks = sorted(path.name for path in REPO.glob("Week_[0-9][0-9]_*") if path.is_dir())
        result = {"content": [{"type": "text", "text": "\n".join(weeks)}]}
    else:
        return {**reply, "error": {"code": -32601, "message": "Method not found"}}
    return {**reply, "result": result}


def main():
    for line in sys.stdin:
        try:
            reply = response(json.loads(line))
        except json.JSONDecodeError:
            reply = {"id": None, "error": {"code": -32700, "message": "Parse error"}}
        if reply is not None:
            print(json.dumps({"jsonrpc": "2.0", **reply}), flush=True)


if __name__ == "__main__":
    main()
