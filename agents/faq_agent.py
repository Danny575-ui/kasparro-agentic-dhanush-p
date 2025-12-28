from agents.base_agent import BaseAgent
from logic_blocks.answer_generator import generate_answer
from templates.faq_template import FAQTemplate
from datetime import datetime

class FAQAgent(BaseAgent):
    """
    Agent responsible for creating FAQ page.
    Input: Questions list + Product data
    Output: FAQ page with 5 Q&As
    """
    
    def __init__(self):
        super().__init__("FAQAgent")
        self.template = FAQTemplate()
    
    def process(self, input_data):
        """Generate FAQ page with answers"""
        questions = input_data['questions']
        product = input_data['product']
        
        self.log("Creating FAQ page...")
        
        # Select top 5 questions (one from each category)
        selected_questions = self._select_top_questions(questions, 5)
        
        # Generate answers for each question
        faq_items = []
        for idx, q in enumerate(selected_questions):
            self.log(f"Generating answer {idx + 1}/{len(selected_questions)}...")
            
            answer = generate_answer(
                question=q['question'],
                product_data=product,
                category=q['category']
            )
            
            faq_items.append({
                "id": idx + 1,
                "question": q['question'],
                "category": q['category'],
                "answer": answer
            })
        
        # Fill template
        faq_data = {
            "page_type": "FAQ",
            "title": f"{product['name']} - Frequently Asked Questions",
            "product_name": product['name'],
            "questions": faq_items,
            "total_questions": len(faq_items),
            "generated_at": datetime.now().isoformat()
        }
        
        faq_json = self.template.fill(faq_data)
        self.log("FAQ page complete!")
        
        return faq_json
    
    def _select_top_questions(self, questions, count):
        """Select diverse questions from different categories"""
        selected = []
        categories_used = set()
        
        # Try to get one from each category first
        for q in questions:
            if q['category'] not in categories_used:
                selected.append(q)
                categories_used.add(q['category'])
                if len(selected) >= count:
                    break
        
        # Fill remaining slots if needed
        for q in questions:
            if len(selected) >= count:
                break
            if q not in selected:
                selected.append(q)
        
        return selected[:count]