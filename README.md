# Query Gini

An AI-powered SQL query generator that translates natural language into SQL queries using LangChain agents and OpenRouter LLMs.

## Overview

Query Gini connects to your database, reads the schema, and uses an AI agent to write accurate SQL queries based on plain English descriptions. It currently supports Microsoft SQL Server, with the architecture designed for extension to other database providers.

## How It Works

1. The agent connects to your SQL Server database and reads the schema via the `read_schema` tool
2. A LangChain agent backed by an OpenRouter LLM receives natural language input
3. The agent inspects the schema and generates a SQL query tailored to your database structure
4. Queries are streamed back as the agent reasons through the request

## Project Structure

```
query-gini/
├── main.py                         # Entry point — agent setup and execution
├── requirements.txt                # Python dependencies
├── sql_reader/
│   ├── ISqlReader.py               # Abstract base class for database readers
│   ├── DatabaseProvider.py         # Enum of supported database providers
│   └── SqlServerReader.py          # SQL Server implementation (mssql-python)
└── tools/
    └── SqlProcessor.py             # LangChain tool wrapper for schema reading
```

## Prerequisites

- Python 3.10+
- A running SQL Server instance
- An [OpenRouter](https://openrouter.ai) API key

## Setup

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd query-gini
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```

5. **Update database connection settings in `main.py`**

   ```python
   sqlServer = SqlProcessor(
       server='localhost',
       port=1433,
       username='your_username',
       password='your_password',
       database='your_database',
       provider=DatabaseProvider.SQL_SERVER
   )
   ```

## Usage

Run the agent with a natural language query:

```bash
python main.py
```

To change the query, edit the `HumanMessage` content in `main.py`:

```python
agent.stream({"messages": [HumanMessage(content="Get all employees hired in 2024")]})
```

The agent will read the database schema, reason about the structure, and print the generated SQL query.

## Supported Database Providers

| Provider      | Status      |
|---------------|-------------|
| SQL Server    | Supported   |
| PostgreSQL    | Planned     |
| MySQL         | Planned     |
| Oracle        | Planned     |
| SQLite        | Planned     |

## Dependencies

| Package               | Purpose                                      |
|-----------------------|----------------------------------------------|
| `langchain`           | Agent framework and tool orchestration       |
| `langchain-core`      | Core LangChain primitives                    |
| `langchain-openrouter`| OpenRouter LLM integration for LangChain     |
| `mssql-python`        | SQL Server database connectivity             |
| `python-dotenv`       | Environment variable management              |
