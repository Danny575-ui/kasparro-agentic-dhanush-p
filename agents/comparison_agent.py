from agents.base_agent import BaseAgent
from logic_blocks.llm_client import OllamaClient
from logic_blocks.comparison_logic import compare, format_comparison_table
from templates.comparison_template import ComparisonTemplate
from datetime import datetime

class ComparisonAgent(BaseAgent):
    """
    Agent responsible for creating comparison page.
    """
    
    def __init__(self):
        super().__init__("ComparisonAgent")
        self.llm = OllamaClient()
        self.template = ComparisonTemplate()
    
    def process(self, input_data):
        """Generate comparison page between two products"""
        self.log("Creating comparison page...")
        
        if 'product_a' in input_data and 'product_b' in input_data:
            product_a = input_data['product_a']
            product_b = input_data['product_b']
        elif 'product' in input_data:
            product_a = input_data['product']
            product_b = self._create_fictional_product_b()
        else:
            raise ValueError("Invalid input")
        
        self.log("Running comparison analysis...")
        comparison = compare(product_a, product_b)
        
        comparison_data = {
            "page_type": "Product Comparison",
            "title": f"{product_a['name']} vs {product_b['name']}",
            "product_a": {
                "name": product_a['name'],
                "concentration": product_a['concentration'],
                "skin_type": product_a['skin_type'],
                "ingredients": product_a['key_ingredients'],
                "benefits": product_a['benefits'],
                "price": product_a['price']
            },
            "product_b": {
                "name": product_b['name'],
                "concentration": product_b['concentration'],
                "skin_type": product_b['skin_type'],
                "ingredients": product_b['key_ingredients'],
                "benefits": product_b['benefits'],
                "price": product_b['price']
            },
            "detailed_comparison": comparison,
            "comparison_analysis": comparison['overall_analysis'],
            "recommendations": comparison['recommendations'],
            "insights": [],
            "comparison_table_html": format_comparison_table(comparison, product_a, product_b),
            "winner": "Both products have strengths",
            "generated_at": datetime.now().isoformat()
        }
        
        comparison_json = self.template.fill(comparison_data)
        self.log("Comparison page complete!")
        return comparison_json
    
    def _create_fictional_product_b(self):
        return {
            "name": "RadiantGlow Vitamin C Plus",
            "concentration": "15% Vitamin C",
            "skin_type": "All skin types",
            "key_ingredients": "Vitamin C, Vitamin E, Ferulic Acid",
            "benefits": "Anti-aging, Brightening, Collagen boost",
            "price": "₹899"
        }