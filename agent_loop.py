from Model.models import Groq

model = Groq()


def get_weather(city):
    return f"the weather of {city} is 50c"


def calculate(expression):
    return "30"


tools = {"get_weathe": get_weather,
         "calculate" : calculate}



tool = tools["get_weathe"]

result = tool("delhi")
print(result)

