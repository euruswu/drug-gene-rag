
import os
import requests
from dotenv import load_dotenv
from pubmed import search_pubmed

load_dotenv()

API_KEY = os.getenv("ZHIPU_API_KEY")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"


def ask_llm(prompt):
    response = requests.post(
        URL,
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": "glm-5.4",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        },
        timeout=120
    )

    response.raise_for_status()
    result = response.json()

    return result["choices"][0]["message"]["content"]


def infer_relationship(gene, drug, cancer="cancer"):
    # Retrieval
    abstracts = search_pubmed(gene, drug, cancer)

    if not abstracts:
        return "Undetermined: No relevant literature found."

    # Augmentation
    prompt = f"""
You are a biomedical AI system analyzing drug-gene relationships.

Gene: {gene}
Drug: {drug}
Cancer type: {cancer}

Based on the literature provided below:

1. Summarize the relevant findings.
2. Determine whether the drug directly targets the gene product.
3. Explain the evidence supporting your conclusion.
4. Cite relevant PMIDs from the provided literature.

Classify the relationship as Target, Non-target, or Undetermined.
Distinguish direct targeting from indirect modulation.
If evidence is insufficient, classify it as Undetermined.
Do not invent references or evidence.

Return your answer in JSON format:
{{
    "Inference": "",
    "Confidence": "",
    "Explanation": "",
    "Summary": "",
    "References": []
}}

Literature:
{abstracts}
"""

    # Generation
    return ask_llm(prompt)


if __name__ == "__main__":
    gene = input("Gene: ")
    drug = input("Drug: ")
    cancer = input("Cancer type (optional): ") or "cancer"

    result = infer_relationship(gene, drug, cancer)

    print("\nResult:")
    print(result)
