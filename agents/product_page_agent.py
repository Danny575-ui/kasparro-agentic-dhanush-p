from agents.base_agent import BaseAgent
from logic_blocks.llm_client import OllamaClient
from logic_blocks.benefits_extractor import extract_benefits, format_benefits_html, get_benefit_summary
from templates.product_template import ProductTemplate
from datetime import datetime

class ProductPageAgent(BaseAgent):
    """
    Agent responsible for creating product description page.
    Input: Product data
    Output: Product page with description and structured benefits
    """
    
    def __init__(self):
        super().__init__("ProductPageAgent")
        self.llm = OllamaClient()
        self.template = ProductTemplate()
    
    def process(self, product_data):
        """Generate product description page with rich details"""
        self.log("Creating product description page...")
        
        # Extract structured benefits using logic block
        self.log("Extracting product benefits...")
        benefits = extract_benefits(product_data)
        benefit_summary = get_benefit_summary(benefits)
        
        # Generate compelling description
        self.log("Generating product description...")
        description = self._generate_description(product_data, benefit_summary)
        
        # Build product page data
        product_page_data = {
            "page_type": "Product Description",
            "title": product_data['name'],
            "product_id": product_data['product_id'],
            "tagline": f"Experience the Power of {product_data['concentration']}",
            "description": description.strip(),
            "benefits": benefits,
            "benefits_html": format_benefits_html(benefits),
            "specifications": {
                "concentration": product_data['concentration'],
                "skin_type": product_data['skin_type'],
                "key_ingredients": product_data['key_ingredients'],
                "benefits_summary": product_data['benefits'],
                "usage": product_data['how_to_use'],
                "side_effects": product_data['side_effects'],
                "price": product_data['price']
            },
            "usage_guide": [
                "Cleanse your face thoroughly before application",
                product_data['how_to_use'],
                "Follow with moisturizer and sunscreen",
                "Use consistently for best results"
            ],
            "target_audience": [
                f"People with {product_data['skin_type'].lower()} skin",
                f"Those seeking {product_data['benefits'].lower()}",
                "Anyone wanting to improve skin radiance"
            ],
            "safety_info": {
                "side_effects": product_data['side_effects'],
                "warnings": ["Perform a patch test before first use", "Avoid contact with eyes", "Use sunscreen during the day"],
                "patch_test_recommended": True
            },
            "generated_at": datetime.now().isoformat()
        }
        
        product_json = self.template.fill(product_page_data)
        self.log("Product page complete!")
        
        return product_json
    
    def _generate_description(self, product_data, benefit_summary):
        """Generate comprehensive 3-paragraph product description"""
        prompt = f"""Write a compelling 3-paragraph product description for this skincare product:

Product: {product_data['name']}
Concentration: {product_data['concentration']}
Skin Type: {product_data['skin_type']}
Ingredients: {product_data['key_ingredients']}
Benefits: {product_data['benefits']}
Usage: {product_data['how_to_use']}
Price: {product_data['price']}

PARAGRAPH 1: Introduction - What is this product and why it's special
PARAGRAPH 2: Key benefits and how the ingredients work together
PARAGRAPH 3: Expected results and why customers love it

Requirements:
- Professional, marketing-focused tone
- Each paragraph should be 3-4 sentences
- Make it compelling but factual
- Do NOT use bullet points

Write the 3 paragraphs now:"""

        description = self.llm.generate(prompt, max_tokens=400)
        return description.strip()