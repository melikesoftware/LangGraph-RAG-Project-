# LangGraph RAG Project

A RAG-based question-answering system built with LangGraph, Gemini, ChromaDB, and Tavily.

## Project Overview

This project uses LangGraph to create a question-answering workflow with conditional routing and self-reflection.

The system analyzes user questions and decides whether to retrieve information from a vector database or perform a web search.

## Workflow

1. **Query Analysis:** Analyzes the user's question.
2. **Routing:** Routes the question to the vector store or web search.
3. **Retrieve:** Retrieves relevant documents from ChromaDB.
4. **Grade Documents:** Evaluates the relevance of retrieved documents.
5. **Web Search:** Searches the web using Tavily when relevant documents are not found.
6. **Generate:** Generates an answer using Gemini.
7. **Hallucination Grader:** Checks whether the generated answer is supported by the retrieved information.
8. **Answer Grader:** Evaluates whether the answer addresses the user's question.

## Technologies

- Python
- LangGraph
- LangChain
- Google Gemini
- ChromaDB
- Tavily Search

## Project Structure

```text
graph/
    chains/
    nodes/
    graph.py
    state.py

main.py
ingestion.py
requirements.txt
README.md
.gitignore
```

## Installation

1. Clone the repository.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

4. Run the ingestion script and then the application:

```bash
python ingestion.py
python main.py
```

## Note

Do not upload your `.env` file or API keys to GitHub.


