from agents.base_agent import BaseAgent
from logic_blocks.llm_client import OllamaClient

class QuestionGeneratorAgent(BaseAgent):
    """Agent for generating questions."""
    
    def __init__(self):
        super().__init__("QuestionGeneratorAgent")
        self.llm = OllamaClient()
    
    def process(self, product_data):
        """Generate 15 categorized questions"""
        self.log("Generating 15 questions...")
        
        prompt = f"""Generate 15 questions about {product_data['name']}.

Categories (3 each): Informational, Safety, Usage, Purchase, Comparison

Format:
1. [Informational] Question?
2. [Safety] Question?
...

Generate now:"""

        response = self.llm.generate(prompt)
        questions = self._parse_questions(response)
        
        if len(questions) < 10:
            questions = self._get_fallback_questions()
        
        self.log(f"Generated {len(questions)} questions")
        return questions[:15]
    
    def _parse_questions(self, response):
        """Parse questions"""
        questions = []
        for line in response.split('\n'):
            if '[' in line and ']' in line:
                try:
                    category = line.split('[')[1].split(']')[0]
                    question = line.split(']')[1].strip().lstrip('0123456789. ')
                    if question:
                        questions.append({"category": category, "question": question})
                except:
                    pass
        return questions
    
    def _get_fallback_questions(self):
        """Fallback questions"""
        return [
            {"category": "Informational", "question": "What is this product?"},
            {"category": "Informational", "question": "What are the ingredients?"},
            {"category": "Informational", "question": "What skin types?"},
            {"category": "Safety", "question": "Any side effects?"},
            {"category": "Safety", "question": "Safe for sensitive skin?"},
            {"category": "Safety", "question": "Safe during pregnancy?"},
            {"category": "Usage", "question": "How to apply?"},
            {"category": "Usage", "question": "When to use?"},
            {"category": "Usage", "question": "Use with other products?"},
            {"category": "Purchase", "question": "What's the price?"},
            {"category": "Purchase", "question": "Where to buy?"},
            {"category": "Purchase", "question": "Money-back guarantee?"},
            {"category": "Comparison", "question": "Compare to others?"},
            {"category": "Comparison", "question": "What makes it unique?"},
            {"category": "Comparison", "question": "Is concentration effective?"}
        ]