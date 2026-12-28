
from agent.tools.date_time import date_time_tool

from agent.tools.files import (
    list_files_tool,
    read_file_tool,
    write_file_tool,
)

from agent.tools.tool import Tool


# All available tools for the AI agent.
TOOLS: dict[str, Tool] = {
    tool.name: tool
    for tool in [
        date_time_tool,
        list_files_tool,
        read_file_tool,
        write_file_tool,
    ]
}
