import httpx
import mcp.types as types
from fastmcp import FastMCP
from mcp.server.lowlevel import Server
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from starlette.requests import Request
from starlette.types import Receive, Scope, Send

import app.api.crud as crud
from app.models.store import DataSourceStore


class DataSourceServer(Server):
    def __init__(self, data_source: DataSourceStore):
        super().__init__("datasource")

        base_url = ""
        if (
            "servers" in data_source.swagger_json
            and data_source.swagger_json["servers"]
        ):
            base_url = data_source.swagger_json["servers"][0]["url"]
        if "base_url" in data_source.config and data_source.config["base_url"]:
            base_url = data_source.config["base_url"]

        api_mcp = FastMCP.from_openapi(
            data_source.swagger_json,
            httpx.AsyncClient(
                base_url=base_url,
                follow_redirects=True,
                headers=data_source.extra_headers,
            ),
        )

        @self.list_tools()
        async def handle_list_tools() -> list[types.Tool]:
            tools = await api_mcp.get_tools()
            return [
                types.Tool(
                    name=tools[k].name,
                    description=tools[k].description,
                    title=tools[k].title,
                    inputSchema=tools[k].parameters,
                    outputSchema=tools[k].output_schema,
                    annotations=tools[k].annotations,
                    _meta=tools[k].meta,
                )
                for k in tools
            ]

        @self.call_tool()
        async def handle_call_tool(
            name: str,
            arguments: dict,
        ) -> types.CallToolResult:
            try:
                result = await api_mcp._tool_manager.call_tool(name, arguments)
                return types.CallToolResult(
                    content=result.content,
                    structuredContent=result.structured_content,
                )
            except Exception as ex:
                return types.CallToolResult(
                    isError=True,
                    content=[types.TextContent(text=f"error: {ex}", type="text")],
                )


async def handle_streamable_http_request(
    scope: Scope, receive: Receive, send: Send
) -> None:
    request = Request(scope, receive=receive, send=send)
    data_source_id = request.query_params.get("id", "")
    data_source = await crud.get_data_source_by_id(data_source_id, raise_on_empty=True)

    server = DataSourceServer(data_source)

    manager = StreamableHTTPSessionManager(
        app=server,
        event_store=None,
        json_response=False,
        stateless=True,
    )

    async with manager.run():
        await manager.handle_request(request.scope, request.receive, request._send)
