
from tools import Tool
from mock_ci.build_service import (
    get_build_status,
    get_failure_logs,
    inspect_commit
)

import httpx

def mock_handler(request: httpx.Request) -> httpx.Response:

    if request.url.path == "/build":
        build_id = request.url.params.get("build_id")

        result = get_build_status(build_id)

        if result is None:
            return httpx.Response(
                404,
                json={"error": "Build not found"}
            )

        return httpx.Response(200, json=result)

    return httpx.Response(
        404,
        json={"error": "Endpoint not found"}
    )

client = httpx.Client(
    transport=httpx.MockTransport(mock_handler),
    base_url= "https://mock-ci"
)


ci_tool_registry = {}

def fetch_build_status(build_id, client):
    response = client.get(
        "/build",
        params={"build_id": build_id}
    )

    response.raise_for_status()
    return response.json()

ci_tool_registry["get_build_status"] = Tool(
    name="get_build_status",
    description="Retrieve the status and metadata of a CI build using its build ID.",
    function= lambda build_id : fetch_build_status(
        build_id=build_id,
        client= client
    ),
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

