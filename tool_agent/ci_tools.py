
from tools import Tool
import httpx

client = httpx.Client(
    base_url= "http://127.0.0.1:8000"
)

ci_tool_registry = {}

def fetch_build_status(build_id, client):
    response = client.get(
        f"/builds/{build_id}"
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

def fetch_failure_logs(client, build_id):
    response = client.get(f"/builds/{build_id}/logs")
    response.raise_for_status()
    return response.json()

ci_tool_registry["get_failure_logs"] = Tool(
    name="get_failure_logs",
    description="Retrieve detailed failure logs for a CI build using its build ID.",
    function = lambda build_id : fetch_failure_logs (
        client = client , 
        build_id = build_id
        ), 
     
    parameters={
        "build_id": "string"
    },
    required=["build_id"]
)

def fetch_inspect_commit(client, commit_id):
    response = client.get(f"/commits/{commit_id}")
    response.raise_for_status()
    return response.json()

ci_tool_registry["inspect_commit"] = Tool(
    name="inspect_commit",
    description="Inspect a source code commit to retrieve its author, message, changed files, and code changes.",
    function = lambda commit_id : fetch_inspect_commit(
        client=client,
        commit_id= commit_id
    ),
    parameters={
        "commit_id": "string"
    },
    required=["commit_id"]
)

