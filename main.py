"""
Notion AI Agent - Query Notion databases using natural language with LangChain agents
"""

import os
from datetime import datetime, date
from pprint import pprint

import dotenv
from notion_client import Client
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import SystemMessage, HumanMessage

# Load environment variables
dotenv.load_dotenv()

# Initialize Notion client
notion = Client(auth=os.environ["NOTION_TOKEN"])
TASKS_DATASOURCE_ID = os.environ["TASKS_DATASOURCE_ID"]


@tool
def fetch_current_date():
    """Fetch the current date."""
    return date.today()


@tool
def fetch_tasks_for_date(
    target_date: date,
    data_source_id: str = TASKS_DATASOURCE_ID,
    date_property: str = "Due Date"
) -> list[dict]:
    """
    Fetch tasks from a Notion data source that have a specific date.
    
    Args:
        target_date: A date string (YYYY-MM-DD), datetime.date, or datetime.datetime object
        data_source_id: The ID of the data source to query (default: TASKS_DATASOURCE_ID)
        date_property: The name of the date property to filter by (default: "Due Date")
    
    Returns:
        List of page objects matching the date filter
    """
    # Convert target_date to ISO format string (YYYY-MM-DD)
    if isinstance(target_date, datetime):
        date_str = target_date.date().isoformat()
    elif isinstance(target_date, date):
        date_str = target_date.isoformat()
    elif isinstance(target_date, str):
        # Validate and use as-is if already in YYYY-MM-DD format
        try:
            datetime.strptime(target_date, "%Y-%m-%d")
            date_str = target_date
        except ValueError:
            raise ValueError(f"Date string must be in YYYY-MM-DD format, got: {target_date}")
    else:
        raise TypeError(f"target_date must be a string, date, or datetime object, got: {type(target_date)}")
    
    # Create filter for the date property
    # Notion date filters use "equals" for exact date matches
    filter_obj = {
        "property": date_property,
        "date": {
            "equals": date_str
        }
    }
    
    # Query the data source with the filter
    all_tasks = []
    start_cursor = None
    
    while True:
        response = notion.data_sources.query(
            data_source_id,
            result_type="page",
            filter=filter_obj,
            start_cursor=start_cursor,
            page_size=100
        )
        
        all_tasks.extend(response.get("results", []))
        
        # Check if there are more pages
        if not response.get("has_more") or not response.get("next_cursor"):
            break
        
        start_cursor = response.get("next_cursor")
    
    return all_tasks


def create_notion_agent():
    """Create and return a LangChain agent configured with Notion tools."""
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1"
    )
    tools = [fetch_current_date, fetch_tasks_for_date]
    return create_agent(llm, tools=tools)


def main():
    """Example usage of the Notion AI agent."""
    agent = create_notion_agent()

    messages = [
        SystemMessage(content="You are a helpful assistant that can fetch tasks from a Notion data source."),
        HumanMessage(content="What are my tasks for today?")
    ]

    response = agent.invoke({"messages": messages})
    pprint(response)


if __name__ == "__main__":
    main()