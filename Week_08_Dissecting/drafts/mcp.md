> Draft — not for submission.

# What is MCP?

The **Model Context Protocol (MCP)** is a standard way for an AI assistant to connect to external tools and data. The assistant’s host application connects to an MCP server, discovers the tools it offers and the inputs they accept, and sends a request when the assistant needs to use one. The server runs the tool and returns the result.

For example, a local coursework server could offer a `list_weeks` tool. The assistant could call it to find which lab weeks are in the repository without needing to know how the server finds them.

Unlike a skill, which gives the assistant instructions, an MCP tool lets it perform an action. Enable only the tools you need: their descriptions can take up space in the model’s context.
