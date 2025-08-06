from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from datetime import datetime
import os
import asyncio

async def run_agent_with_prompt(prompt: str) -> str:
    server_params = StdioServerParameters(
        command="python",
        args=[
            os.path.join(os.path.dirname(__file__), "tools/main.py"),
            
        ],
    )

    model = ChatOllama(model="qwen2.5")

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_react_agent(model, tools)

            now = datetime.now()
            fecha_actual = now.strftime("%-d de %B de %Y")
            hora_actual = now.strftime("%H:%M")

            messages = [
                {"role": "system", "content": f"Hoy es {fecha_actual}, son las {hora_actual}."},
                {"role": "user", "content": prompt}
            ]

            response = None
            async for step in agent.astream({"messages": messages}):
                response = step

            final = response["agent"]["messages"][-1].content
            return final