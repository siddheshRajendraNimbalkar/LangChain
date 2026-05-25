from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

ChartModel = ChatOpenAI(model="gpt-3.5-turbo-16k")

result = ChartModel.invoke("Tell me a dark joke")

print(result)
print("-----------")
print(result.content)