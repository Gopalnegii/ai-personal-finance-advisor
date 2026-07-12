from core.llm import invoke
from prompts.Investement_prompt import INVESTMENT_PROMPT


def get_investment_analysis(
    user_input: str,
    financial_data: dict,
    calculated_data: dict,
) -> str:

    prompt = f"""
{INVESTMENT_PROMPT}

User Query:
{user_input}

Financial Data:
{financial_data}

Calculated Data:
{calculated_data}
"""

    response = invoke(prompt)

    print("\nRAW RESPONSE:")
    print(response)

    return response