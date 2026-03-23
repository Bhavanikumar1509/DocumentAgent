import os
from agno.agent import Agent
from agno.models.google import Gemini
from retriever import retrieve
from loguru import logger

GEMINI_MODEL= os.environ.get("GEMINI_MODEL", "gemini-2.5-flash-lite")

def retrieve_tool(query: str) -> str:
    """Fetch relevant company document chunks based on the query"""
    try:
        logger.debug(f"Retrieving documents for query: {query}")
        docs = retrieve(query)
        if not docs:
            return "Not found in documents"

        return "\n\n".join(docs[:5])
    except Exception as e:
        return f"Error retrieving documents: {str(e)}"



class CompanyDocAgent:
    def __init__(self):
        self.tools = [retrieve_tool]

        self.agent = Agent(
            name="Leadership Insight Agent",

            model=Gemini(
                id=GEMINI_MODEL,
            ),

            tools=self.tools,

            instructions="""
        You are an AI assistant for company leadership.

        STRICT RULES:
        - ALWAYS use the 'retrieve' tool before answering
        - Answer ONLY from retrieved context
        - Do NOT use prior knowledge
        - Be concise and factual
        - Highlight:
            - trends
            - risks
            - performance insights
        - If no data found, say: "Not found in documents"
        """,
            markdown=True
        )

    def answer_question(self, question: str) -> str:
        response = self.agent.run(question)
        return response.content if hasattr(response, "content") else str(response)



if __name__ == "__main__":

    agent = CompanyDocAgent()
    question = "What is our current revenue trend?"
    answer = agent.answer_question(question)

    logger.info("\n=== ANSWER ===\n")
    logger.info(answer)