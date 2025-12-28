class ProductTemplate:
    """
    Template for Product Description page structure.
    """
    
    def __init__(self):
        self.structure = {
            "page_type": str,
            "title": str,
            "product_id": str,
            "description": str,
            "specifications": dict,
            "generated_at": str
        }
    
    def fill(self, data):
        """Fill template with data"""
        return {
            "page_type": data.get("page_type", "Product Description"),
            "title": data.get("title", ""),
            "product_id": data.get("product_id", ""),
            "description": data.get("description", ""),
            "specifications": data.get("specifications", {}),
            "generated_at": data.get("generated_at", "")
        }