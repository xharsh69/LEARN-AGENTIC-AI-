from agents.Search_agent import search_agent

agent = search_agent()

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Find the current AQI and weather in Delhi, India."
        }
    ]
})

print(result["messages"][-1].content)


from langchain import hub

prompt = hub.pull()