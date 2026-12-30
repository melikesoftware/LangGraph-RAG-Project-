
from dotenv import load_dotenv
load_dotenv()

from graph.graph import app



if __name__=="__main__":
  #print(app.invoke(input={"question":"What is the weather in Istanbul?","documents": []}))

  #print(app.invoke(input={"question": "Explain embeddings in machine learning", "documents": [] }))

  #print(app.invoke(input={"question": "What is Retrieval-Augmented Generation?", "documents": []}))

  #print(app.invoke(input={"question": "Who is the current president of the United States?", "documents": []}))

  #print(app.invoke(input={"question": "What is the current price of Bitcoin?", "documents": []}))

  print(app.invoke(input={"question": "What is the capital of Germany?", "documents": []}))

