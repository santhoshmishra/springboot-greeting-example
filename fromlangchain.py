from langchain.llms import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Define a prompt template for the one-shot operation
prompt_template = PromptTemplate(
    input_variables=["task_description"],
    template="You are an expert LLM Ops assistant.\nTask: {task_description}\nPlease provide a concise and actionable output."
)

# Initialize the LLM (using OpenAI as an example)
llm = OpenAI(temperature=0.2, model_name="gpt-4o-mini")

# Create the chain
lan_chain = LLMChain(llm=llm, prompt=prompt_template)

def lan_chain_one_shot(task_desc: str) -> str:
    """
    Runs a one-shot task on the LAN Chain and returns the LLM output.
    """
    # Call the chain with the input task description
    response = lan_chain.run(task_description=task_desc)
    return response

# Example usage
if __name__ == "__main__":
    task = "Describe best practices for monitoring large language model operations."
    output = lan_chain_one_shot(task)
    print("One-shot LAN Chain output:\n", output)
