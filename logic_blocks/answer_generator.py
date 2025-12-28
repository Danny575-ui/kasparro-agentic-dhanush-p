from logic_blocks.llm_client import OllamaClient

def generate_answer(question, product_data, category="General"):
    """
    Reusable logic block for generating answers.
    Used by FAQ agent and potentially other agents.
    """
    llm = OllamaClient()
    
    prompt = f"""Answer this question about the product concisely (2-3 sentences max):

Question: {question}
Category: {category}

Product Information:
- Name: {product_data['name']}
- Concentration: {product_data['concentration']}
- Skin Type: {product_data['skin_type']}
- Ingredients: {product_data['key_ingredients']}
- Benefits: {product_data['benefits']}
- Usage: {product_data['how_to_use']}
- Side Effects: {product_data['side_effects']}
- Price: {product_data['price']}

Provide a clear, helpful answer in 2-3 sentences:"""

    answer = llm.generate(prompt, max_tokens=150)
    return answer.strip()