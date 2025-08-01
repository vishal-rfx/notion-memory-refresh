import asyncio
from agents import Runner, trace, Agent
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv
import os

from utils import NotionManager, SUMMARIZER_INSTRUCTIONS, USER_INPUT_INSTRUCTIONS
from agentic_tools import page_id_gaurdrail_input, email_sender

load_dotenv(override=True)

MODEL = os.getenv("MODEL")
NOTION_API_KEY = os.getenv("NOTION_API_KEY")




async def main():
    notion_manager = NotionManager()
    page = notion_manager.get_random_page()
    if not page:
        print("No page found")
        return
    page_id = page.id
    user_input = USER_INPUT_INSTRUCTIONS + ' ' + page_id


    mcp_params = {
        "command": "npx",
        "args": ["-y", "mcp-remote", "https://mcp.notion.com/mcp"],
        "env": {
            "NOTION_TOKEN": NOTION_API_KEY
        }
    }

    async with MCPServerStdio(params=mcp_params, client_session_timeout_seconds=60) as server:
        agent = Agent(
            name="NotionSummarizer using Remote MCP",
            instructions=SUMMARIZER_INSTRUCTIONS,
            model= MODEL,
            mcp_servers=[server],
            input_guardrails=[page_id_gaurdrail_input],
            handoffs=[email_sender]
        )

        with trace("Notion-Memory-Refresh"):
            result = await Runner.run(agent, user_input)

        print(result.final_output)




if __name__ == "__main__":
    asyncio.run(main())









