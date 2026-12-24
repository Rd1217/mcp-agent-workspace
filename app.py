import os, json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from mcp.server.fastmcp import FastMCP
from openai import OpenAI

mcp=FastMCP("workspace")
app=FastAPI(title="MCP Agent Workspace")

@mcp.tool()
def add(a: float,b: float)->float:
    return a+b

@mcp.tool()
def word_count(text: str)->int:
    return len(text.split())

TOOLS={"add":add,"word_count":word_count}
class Call(BaseModel):
    name: str
    arguments: dict

@app.post("/execute")
def execute(call: Call):
    if call.name not in TOOLS:
        raise HTTPException(400,"Unknown tool")
    try:
        return {"tool":call.name,"result":TOOLS[call.name](**call.arguments)}
    except (TypeError,ValueError) as e:
        raise HTTPException(400,str(e))

class Task(BaseModel):
    prompt: str = Field(min_length=1,max_length=4000)

@app.post("/agent")
def agent(task: Task):
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(503,"Set OPENAI_API_KEY or use /execute")
    specs=[{"type":"function","function":{"name":"add","description":"Add two numbers","parameters":{"type":"object","properties":{"a":{"type":"number"},"b":{"type":"number"}},"required":["a","b"]}}},{"type":"function","function":{"name":"word_count","description":"Count words","parameters":{"type":"object","properties":{"text":{"type":"string"}},"required":["text"]}}}]
    response=OpenAI().chat.completions.create(model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),messages=[{"role":"user","content":task.prompt}],tools=specs,tool_choice="required")
    return {"calls":[execute(Call(name=t.function.name,arguments=json.loads(t.function.arguments))) for t in response.choices[0].message.tool_calls or []]}

if __name__=="__main__":
    mcp.run(transport="stdio")
