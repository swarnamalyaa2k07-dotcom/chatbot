import os
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

groq_api_key = os.environ["GROQ_API_KEY"]
tavily_api_key = os.environ["TAVILY_API_KEY"]

agent = Agent(
    "groq:openai/gpt-oss-20b",
    tools=[tavily_search_tool(tavily_api_key)],
    system_prompt="You are a helpful assistant that can answer questions about groq",
)


async def search_result(query: str):
    response = await agent.run(query)
    return response.output