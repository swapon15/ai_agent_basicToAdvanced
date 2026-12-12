
from tools import Tool
from mock_ci.build_service import (
    get_build_status,
    get_failure_logs,
    inspect_commit,
    inspect_commit_version_two
)

ci_tool_registry = {}

ci_tool_registry["get_build_status"] = Tool(
    name="get_build_status",
    description="Retrieve the status and metadata of a CI build using its build ID.",
    function=get_build_status,
    parameters={
        "build_id": "string"
    },
    required=["build_id"]
)

ci_tool_registry["get_failure_logs"] = Tool(
    name="get_failure_logs",
    description="Retrieve detailed failure logs for a CI build using its build ID.",
    function=get_failure_logs,
    parameters={
        "build_id": "string"
    },
    required=["build_id"]
)

ci_tool_registry["inspect_commit"] = Tool(
    name="inspect_commit",
    description="Inspect a source code commit to retrieve its author, message, changed files, and code changes.",
    function=inspect_commit,
    parameters={
        "commit_id": "string"
    },
    required=["commit_id"]
)

ci_tool_registry["inspect_commit_version_two"] = Tool(
    name="inspect_commit_version_two",
    description="Inspect a source code commit to retrieve its author, message, changed files, and code changes.",
    function=inspect_commit_version_two,
    parameters={
        "commit_id": "string"
    },
    required=["commit_id"]
)
