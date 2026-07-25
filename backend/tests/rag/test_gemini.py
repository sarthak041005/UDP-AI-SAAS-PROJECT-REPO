print("Step 1")

from app.rag.llm.gemini import GeminiLLM

print("Step 2")

llm = GeminiLLM().get_llm()

print("Step 3")

response = llm.invoke("Hello")

print("Step 4")

print(response)

print("Step 5")

print(response.content)

print("Done")