from transformers import pipeline

from app.rag.prompts.prompt import PROMPT_TEMPLATE


class QAChain:

    def __init__(self):

        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )

    def answer(self, question, docs):

        context = "\n".join([doc.page_content for doc in docs])

        prompt = PROMPT_TEMPLATE.format(
            context=context,
            question=question
        )

        response = self.llm(
            prompt,
            max_new_tokens=200
        )

        return response[0]["generated_text"]