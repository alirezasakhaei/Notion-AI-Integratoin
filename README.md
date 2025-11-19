# Notion AI Agent

A LangChain-powered AI agent that can query and interact with Notion databases using natural language.

## Features

- 🤖 Natural language queries to Notion databases
- 📅 Automatic date-based task filtering
- 🔧 LangChain agent with tool calling capabilities
- 🔄 Pagination support for large datasets
- 🎯 Type-safe Python implementation

## Prerequisites

- Python 3.8+
- A Notion account with API access
- OpenRouter API key (or any OpenAI-compatible API)

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd Notion
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```env
NOTION_TOKEN=your_notion_integration_token
TASKS_DATASOURCE_ID=your_notion_database_id
OPENROUTER_API_KEY=your_openrouter_api_key
```

## Getting Notion Credentials

### 1. Create a Notion Integration

1. Go to [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Click **"+ New integration"**
3. Give it a name (e.g., "AI Task Manager")
4. Select the workspace you want to use
5. Copy the **Internal Integration Token** - this is your `NOTION_TOKEN`

### 2. Share Database with Integration

1. Open your Notion database
2. Click the **"..."** menu in the top right
3. Scroll down and click **"Add connections"**
4. Select your integration

### 3. Get Database ID

The database ID is in the URL when viewing your database:
```
https://www.notion.so/workspace/<DATABASE_ID>?v=...
```

Copy the `DATABASE_ID` part and use it as `TASKS_DATASOURCE_ID`.

## Usage

### Basic Example

```python
from main import create_notion_agent
from langchain_core.messages import HumanMessage, SystemMessage

# Create the agent
agent = create_notion_agent()

# Query your tasks
messages = [
    SystemMessage(content="You are a helpful assistant that can fetch tasks from a Notion data source."),
    HumanMessage(content="What are my tasks for today?")
]

response = agent.invoke({"messages": messages})
print(response)
```

### Run the Example

```bash
python main.py
```

### Available Tools

The agent has access to the following tools:

#### `fetch_current_date()`
Returns the current date.

**Example:**
```python
"What's today's date?"
```

#### `fetch_tasks_for_date(target_date, data_source_id, date_property)`
Fetches tasks from a Notion database filtered by a specific date.

**Parameters:**
- `target_date`: Date string (YYYY-MM-DD), `datetime.date`, or `datetime.datetime`
- `data_source_id`: Notion database ID (optional, defaults to `TASKS_DATASOURCE_ID`)
- `date_property`: Name of the date property to filter by (default: "Due Date")

**Example queries:**
```python
"What are my tasks for today?"
"Show me tasks due on 2025-01-15"
"What's on my todo list for tomorrow?"
```

## Project Structure

```
Notion/
├── main.py              # Main application with agent and tools
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## How It Works

1. **Tools Definition**: LangChain tools are defined using the `@tool` decorator
2. **Agent Creation**: A LangChain agent is created with access to Notion tools
3. **Natural Language Processing**: The LLM decides which tools to call based on user queries
4. **Tool Execution**: The agent automatically executes the appropriate tools
5. **Response Generation**: Results are formatted into a natural language response

## Extending the Agent

### Adding New Tools

You can add new Notion-related tools by following this pattern:

```python
from langchain_core.tools import tool

@tool
def your_custom_tool(param1: str, param2: int) -> dict:
    """
    Description of what your tool does.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value
    """
    # Your implementation here
    return result
```

Then add it to the tools list in `create_notion_agent()`:

```python
tools = [fetch_current_date, fetch_tasks_for_date, your_custom_tool]
```

## Common Issues

### "Could not find database"
Make sure:
1. Your integration is connected to the database
2. The database ID is correct
3. Your `NOTION_TOKEN` has the right permissions

### "Invalid request URL"
Verify that:
1. Your Notion API token is valid
2. The database ID format is correct (no dashes if copied from URL)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Resources

- [Notion API Documentation](https://developers.notion.com)
- [LangChain Documentation](https://python.langchain.com)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [notion-client Python SDK](https://github.com/ramnes/notion-sdk-py)
