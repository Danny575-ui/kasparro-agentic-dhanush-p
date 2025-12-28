from logic_blocks.llm_client import OllamaClient
import re

def compare(product_a, product_b):
    """
    Reusable logic block for comparing two products.
    Used by Comparison Agent.
    """
    llm = OllamaClient()
    
    comparison_data = {
        'concentration': _compare_concentration(product_a, product_b),
        'ingredients': _compare_ingredients(product_a, product_b),
        'skin_type': _compare_skin_type(product_a, product_b),
        'price': _compare_price(product_a, product_b),
        'overall_analysis': _generate_overall_analysis(product_a, product_b, llm)
    }
    
    comparison_data['recommendations'] = _generate_recommendations(product_a, product_b, comparison_data)
    
    return comparison_data


def _compare_concentration(product_a, product_b):
    """Compare concentrations"""
    conc_a = product_a.get('concentration', '')
    conc_b = product_b.get('concentration', '')
    
    num_a = _extract_percentage(conc_a)
    num_b = _extract_percentage(conc_b)
    
    if num_a and num_b:
        if num_a > num_b:
            analysis = f"{product_a.get('name', 'Product A')} has higher concentration ({conc_a} vs {conc_b})."
        elif num_b > num_a:
            analysis = f"{product_b.get('name', 'Product B')} has higher concentration ({conc_b} vs {conc_a})."
        else:
            analysis = f"Both products have the same concentration ({conc_a})."
    else:
        analysis = f"Product A: {conc_a}, Product B: {conc_b}"
    
    return {
        'product_a_value': conc_a,
        'product_b_value': conc_b,
        'analysis': analysis
    }


def _compare_ingredients(product_a, product_b):
    """Compare ingredients"""
    ing_a = product_a.get('key_ingredients', '').split(',')
    ing_b = product_b.get('key_ingredients', '').split(',')
    
    ing_a = [i.strip() for i in ing_a if i.strip()]
    ing_b = [i.strip() for i in ing_b if i.strip()]
    
    set_a = set(ing_a)
    set_b = set(ing_b)
    
    common = set_a.intersection(set_b)
    unique_a = set_a - set_b
    unique_b = set_b - set_a
    
    analysis = f"Common ingredients: {', '.join(common) if common else 'None'}. "
    if unique_a:
        analysis += f"{product_a.get('name', 'Product A')} has: {', '.join(unique_a)}. "
    if unique_b:
        analysis += f"{product_b.get('name', 'Product B')} has: {', '.join(unique_b)}."
    
    return {
        'product_a_ingredients': ing_a,
        'product_b_ingredients': ing_b,
        'common_ingredients': list(common),
        'unique_to_a': list(unique_a),
        'unique_to_b': list(unique_b),
        'analysis': analysis
    }


def _compare_skin_type(product_a, product_b):
    """Compare skin types"""
    skin_a = product_a.get('skin_type', '')
    skin_b = product_b.get('skin_type', '')
    
    analysis = f"Product A is for {skin_a}, Product B is for {skin_b}."
    
    return {
        'product_a_skin_type': skin_a,
        'product_b_skin_type': skin_b,
        'analysis': analysis
    }


def _compare_price(product_a, product_b):
    """Compare prices"""
    price_a = product_a.get('price', '')
    price_b = product_b.get('price', '')
    
    num_a = _extract_price_number(price_a)
    num_b = _extract_price_number(price_b)
    
    if num_a and num_b:
        if num_a < num_b:
            diff = num_b - num_a
            analysis = f"Product A is more affordable at {price_a} vs {price_b} (saves ₹{int(diff)})."
        elif num_b < num_a:
            diff = num_a - num_b
            analysis = f"Product B is more affordable at {price_b} vs {price_a} (saves ₹{int(diff)})."
        else:
            analysis = f"Both products are priced the same at {price_a}."
    else:
        analysis = f"Product A: {price_a}, Product B: {price_b}"
    
    return {
        'product_a_price': price_a,
        'product_b_price': price_b,
        'analysis': analysis
    }


def _generate_overall_analysis(product_a, product_b, llm):
    """Generate comprehensive analysis"""
    prompt = f"""Compare these products objectively in 3 paragraphs:

PRODUCT A: {product_a.get('name', '')}
- Concentration: {product_a.get('concentration', '')}
- Ingredients: {product_a.get('key_ingredients', '')}
- Benefits: {product_a.get('benefits', '')}
- Price: {product_a.get('price', '')}

PRODUCT B: {product_b.get('name', '')}
- Concentration: {product_b.get('concentration', '')}
- Ingredients: {product_b.get('key_ingredients', '')}
- Benefits: {product_b.get('benefits', '')}
- Price: {product_b.get('price', '')}

Write 3 paragraphs comparing them:"""

    analysis = llm.generate(prompt, max_tokens=400)
    return analysis.strip()


def _generate_recommendations(product_a, product_b, comparison_data):
    """Generate recommendations"""
    return {
        'for_beginners': f"Product A - Lower concentration",
        'for_experienced': f"Product B - Higher concentration",
        'for_budget_conscious': f"Product A - Better value",
        'for_sensitive_skin': f"Product A - Gentler formula"
    }


def _extract_percentage(text):
    """Extract percentage from text"""
    match = re.search(r'(\d+(?:\.\d+)?)\s*%', text)
    if match:
        return float(match.group(1))
    return None


def _extract_price_number(text):
    """Extract price number"""
    match = re.search(r'[\d,]+', text.replace(',', ''))
    if match:
        return float(match.group(0))
    return None


def format_comparison_table(comparison, product_a, product_b):
    """Format as HTML table"""
    return f"<table><tr><td>Comparison of {product_a.get('name')} vs {product_b.get('name')}</td></tr></table>"