from agents.base_agent import BaseAgent
from logic_blocks.llm_client import OllamaClient

class QuestionGeneratorAgent(BaseAgent):
    """
    Agent responsible for generating 15 categorized questions.
    Input: Parsed product data
    Output: List of 15 questions with categories
    """
    
    def __init__(self):
        super().__init__("QuestionGeneratorAgent")
        self.llm = OllamaClient()
        self.categories = ["Informational", "Safety", "Usage", "Purchase", "Comparison"]
    
    def process(self, product_data):
        """Generate 15 categorized questions"""
        self.log("Generating 15 categorized questions...")
        
        prompt = f"""Generate EXACTLY 15 questions about this product, 3 questions per category.

Product: {product_data['name']}
Concentration: {product_data['concentration']}
Skin Type: {product_data['skin_type']}
Ingredients: {product_data['key_ingredients']}
Benefits: {product_data['benefits']}
Usage: {product_data['how_to_use']}
Side Effects: {product_data['side_effects']}
Price: {product_data['price']}

Categories (3 questions each):
1. Informational - Basic product info
2. Safety - Side effects, concerns
3. Usage - How to use, when to use
4. Purchase - Price, availability
5. Comparison - vs other products

Format EXACTLY like this:
1. [Informational] What is GlowBoost Vitamin C Serum?
2. [Safety] Are there any side effects?
...
15. [Comparison] How does it compare to other serums?

Generate all 15 questions now:"""

        response = self.llm.generate(prompt)
        questions = self._parse_questions(response)
        
        # Fallback if parsing fails
        if len(questions) < 15:
            self.log("Using fallback questions...")
            questions = self._get_fallback_questions()
        
        self.log(f"Generated {len(questions)} questions")
        return questions
    
    def _parse_questions(self, response):
        """Parse LLM response into structured questions"""
        questions = []
        lines = response.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Try to extract category and question
            if '[' in line and ']' in line:
                try:
                    # Format: "1. [Category] Question text"
                    parts = line.split(']', 1)
                    category = parts[0].split('[')[1].strip()
                    question = parts[1].strip()
                    
                    # Remove leading numbers
                    question = question.lstrip('0123456789. ')
                    
                    if question:
                        questions.append({
                            "category": category,
                            "question": question
                        })
                except:
                    continue
        
        return questions[:15]  # Return max 15
    
    def _get_fallback_questions(self):
        """Hardcoded fallback questions if LLM fails"""
        return [
            {"category": "Informational", "question": "What is GlowBoost Vitamin C Serum?"},
            {"category": "Informational", "question": "What are the key ingredients in this serum?"},
            {"category": "Informational", "question": "What skin types is this product suitable for?"},
            {"category": "Safety", "question": "Are there any side effects of using this serum?"},
            {"category": "Safety", "question": "Can I use this if I have sensitive skin?"},
            {"category": "Safety", "question": "Is it safe to use during pregnancy?"},
            {"category": "Usage", "question": "How do I apply GlowBoost Vitamin C Serum?"},
            {"category": "Usage", "question": "When should I use this product in my routine?"},
            {"category": "Usage", "question": "Can I use it with other skincare products?"},
            {"category": "Purchase", "question": "What is the price of this serum?"},
            {"category": "Purchase", "question": "Where can I buy GlowBoost Vitamin C Serum?"},
            {"category": "Purchase", "question": "Is there a money-back guarantee?"},
            {"category": "Comparison", "question": "How does this compare to other Vitamin C serums?"},
            {"category": "Comparison", "question": "What makes this product different from competitors?"},
            {"category": "Comparison", "question": "Is 10% concentration effective compared to higher concentrations?"}
        ]