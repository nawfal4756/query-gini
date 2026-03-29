from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openrouter import ChatOpenRouter
from sql_reader.DatabaseProvider import DatabaseProvider
from tools.SqlProcessor import SqlProcessor

load_dotenv()  # Load environment variables from .env file

sqlServer = SqlProcessor(server='localhost', port=1430, username='sa', password='Password@1234', database='DemoDatabase', provider=DatabaseProvider.SQL_SERVER)

model = ChatOpenRouter(
    model="openai/gpt-oss-120b:free",
)

agent = create_agent(
    model=model,
    tools=[sqlServer.read_schema],
    name="SQL Writer",
    system_prompt="""You are a helpful assistant that writes SQL queries based on user input. 
    You will have access to the following tools: read_schema. Read the schema through the tool available. 
    Always write SQL queries in a code block format. 
    If you don't know the answer, say you don't know.""")

for chunk in agent.stream({"messages": [HumanMessage(content="Get all the employees")]}, stream_mode="values"):
    latest_message = chunk["messages"][-1]
    if latest_message.content:
        if isinstance(latest_message, HumanMessage):
            print(f"User: {latest_message.content}")
        elif isinstance(latest_message, AIMessage):
            print(f"Agent: {latest_message.content}")
    elif latest_message.tool_calls:
        print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")