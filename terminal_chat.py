from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env
load_dotenv()


def main():
    # Create the OpenAI chat model
    model = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )

    # Create the prompt template
    prompt = ChatPromptTemplate.from_template(
        "You are a helpful assistant. Answer the following question:\n\n{question}"
    )

    # Create the chain
    chain = prompt | model | StrOutputParser()

    print("Chat started! Type 'exit' to quit.\n")


    while True:
        question= input("You:")
        if question.lower() =="exit":
            print("Exiting the chat. Goodbye!")
            break
        answer= chain.invoke({"question":question})
        print("Answer:")
        print(f"\nAI: {answer}\n")


if __name__ == "__main__":
    main()