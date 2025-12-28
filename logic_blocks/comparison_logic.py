from logic_blocks.llm_client import OllamaClient

def compare(product_a, product_b):
    """
    Reusable logic block for comparing two products.
    Used by Comparison Agent.
    
    Input: Two product dicts
    Output: Comparison dict with detailed analysis
    """
    llm = OllamaClient()
    
    # Generate comparison analysis
    comparison_data = {
        'concentration': _compare_concentration(product_a, product_b),
        'ingredients': _compare_ingredients(product_a, product_b),
        'skin_type': _compare_skin_type(product_a, product_b),
        'price': _compare_price(product_a, product_b),
        'overall_analysis': _generate_overall_analysis(product_a, product_b, llm)
    }
    
    # Determine winner for different use cases
    comparison_data['recommendations'] = _generate_recommendations(product_a, product_b, comparison_data)
    
    return comparison_data


def _compare_concentration(product_a, product_b):
    """Compare vitamin C concentrations"""
    conc_a = product_a.get('concentration', '')
    conc_b = product_b.get('concentration', '')
    
    # Extract numeric values
    num_a = _extract_percentage(conc_a)
    num_b = _extract_percentage(conc_b)
    
    if num_a and num_b:
        if num_a > num_b:
            winner = product_a.get('name', 'Product A')
            analysis = f"{winner} has higher concentration ({conc_a} vs {conc_b}), which may provide stronger effects but could be more irritating."
        elif num_b > num_a:
            winner = product_b.get('name', 'Product B')
            analysis = f"{winner} has higher concentration ({conc_b} vs {conc_a}), which may provide stronger effects but could be more irritating."
        else:
            analysis = f"Both products have the same concentration ({conc_a}), so effectiveness should be similar."
    else:
        analysis = f"{product_a.get('name', 'Product A')}: {conc_a}, {product_b.get('name', 'Product B')}: {conc_b}"
    
    return {
        'product_a_value': conc_a,
        'product_b_value': conc_b,
        'analysis': analysis
    }


def _compare_ingredients(product_a, product_b):
    """Compare ingredient lists"""
    ing_a = product_a.get('key_ingredients', '').split(',')
    ing_b = product_b.get('key_ingredients', '').split(',')
    
    # Clean up
    ing_a = [i.strip() for i in ing_a if i.strip()]
    ing_b = [i.strip() for i in ing_b if i.strip()]
    
    # Find common and unique
    set_a = set(ing_a)
    set_b = set(ing_b)
    
    common = set_a.intersection(set_b)
    unique_a = set_a - set_b
    unique_b = set_b - set_a
    
    analysis = f"Common ingredients: {', '.join(common) if common else 'None'}. "
    
    if unique_a:
        analysis += f"{product_a.get('name', 'Product A')} uniquely contains: {', '.join(unique_a)}. "
    
    if unique_b:
        analysis += f"{product_b.get('name', 'Product B')} uniquely contains: {', '.join(unique_b)}."
    
    return {
        'product_a_ingredients': ing_a,
        'product_b_ingredients': ing_b,
        'common_ingredients': list(common),
        'unique_to_a': list(unique_a),
        'unique_to_b': list(unique_b),
        'analysis': analysis
    }


def _compare_skin_type(product_a, product_b):
    """Compare skin type compatibility"""
    skin_a = product_a.get('skin_type', '').lower()
    skin_b = product_b.get('skin_type', '').lower()
    
    if 'all' in skin_b and 'all' not in skin_a:
        analysis = f"{product_b.get('name', 'Product B')} is suitable for all skin types, making it more versatile than {product_a.get('name', 'Product A')} which is designed for {skin_a}."
    elif 'all' in skin_a and 'all' not in skin_b:
        analysis = f"{product_a.get('name', 'Product A')} is suitable for all skin types, making it more versatile than {product_b.get('name', 'Product B')} which is designed for {skin_b}."
    elif skin_a == skin_b:
        analysis = f"Both products target the same skin types: {skin_a}."
    else:
        analysis = f"{product_a.get('name', 'Product A')} is for {skin_a}, while {product_b.get('name', 'Product B')} is for {skin_b}. Choose based on your skin type."
    
    return {
        'product_a_skin_type': product_a.get('skin_type', ''),
        'product_b_skin_type': product_b.get('skin_type', ''),
        'analysis': analysis
    }


def _compare_price(product_a, product_b):
    """Compare prices"""
    price_a = product_a.get('price', '')
    price_b = product_b.get('price', '')
    
    # Extract numeric values
    num_a = _extract_price_number(price_a)
    num_b = _extract_price_number(price_b)
    
    if num_a and num_b:
        diff = abs(num_a - num_b)
        percent_diff = (diff / min(num_a, num_b)) * 100
        
        if num_a < num_b:
            analysis = f"{product_a.get('name', 'Product A')} is more affordable at {price_a} compared to {price_b}, saving ₹{int(diff)} ({percent_diff:.0f}% cheaper)."
        elif num_b < num_a:
            analysis = f"{product_b.get('name', 'Product B')} is more affordable at {price_b} compared to {price_a}, saving ₹{int(diff)} ({percent_diff:.0f}% cheaper)."
        else:
            analysis = f"Both products are priced the same at {price_a}."
    else:
        analysis = f"{product_a.get('name', 'Product A')}: {price_a}, {product_b.get('name', 'Product B')}: {price_b}"
    
    return {
        'product_a_price': price_a,
        'product_b_price': price_b,
        'analysis': analysis
    }


def _generate_overall_analysis(product_a, product_b, llm):
    """Generate comprehensive analysis using LLM"""
    prompt = f"""Compare these two products and provide an objective analysis:

PRODUCT A: {product_a.get('name', '')}
- Concentration: {product_a.get('concentration', '')}
- Skin Type: {product_a.get('skin_type', '')}
- Ingredients: {product_a.get('key_ingredients', '')}
- Benefits: {product_a.get('benefits', '')}
- Price: {product_a.get('price', '')}

PRODUCT B: {product_b.get('name', '')}
- Concentration: {product_b.get('concentration', '')}
- Skin Type: {product_b.get('skin_type', '')}
- Ingredients: {product_b.get('key_ingredients', '')}
- Benefits: {product_b.get('benefits', '')}
- Price: {product_b.get('price', '')}

Provide a 3-paragraph objective comparison covering:
1. Effectiveness and formulation
2. Value for money
3. Which product is better for different user needs

Be objective and balanced:"""

    analysis = llm.generate(prompt, max_tokens=400)
    return analysis.strip()


def _generate_recommendations(product_a, product_b, comparison_data):
    """Generate personalized recommendations"""
    recommendations = {
        'for_beginners': '',
        'for_experienced': '',
        'for_budget_conscious': '',
        'for_sensitive_skin': ''
    }
    
    name_a = product_a.get('name', 'Product A')
    name_b = product_b.get('name', 'Product B')
    
    # Extract concentrations
    conc_a = _extract_percentage(product_a.get('concentration', ''))
    conc_b = _extract_percentage(product_b.get('concentration', ''))
    
    # Beginners recommendation
    if conc_a and conc_b:
        if conc_a < conc_b:
            recommendations['for_beginners'] = f"{name_a} - Lower concentration is gentler for first-time users"
        else:
            recommendations['for_beginners'] = f"{name_b} - Lower concentration is gentler for first-time users"
    
    # Experienced users
    if conc_a and conc_b:
        if conc_a > conc_b:
            recommendations['for_experienced'] = f"{name_a} - Higher concentration for maximum results"
        else:
            recommendations['for_experienced'] = f"{name_b} - Higher concentration for maximum results"
    
    # Budget conscious
    price_a = _extract_price_number(product_a.get('price', ''))
    price_b = _extract_price_number(product_b.get('price', ''))
    
    if price_a and price_b:
        if price_a < price_b:
            recommendations['for_budget_conscious'] = f"{name_a} - Better value at {product_a.get('price', '')}"
        else:
            recommendations['for_budget_conscious'] = f"{name_b} - Better value at {product_b.get('price', '')}"
    
    # Sensitive skin
    skin_a = product_a.get('skin_type', '').lower()
    if 'sensitive' in skin_a or (conc_a and conc_a <= 10):
        recommendations['for_sensitive_skin'] = f"{name_a} - Formulated for sensitive skin"
    else:
        recommendations['for_sensitive_skin'] = f"{name_b} - May be gentler for sensitive skin"
    
    return recommendations


def _extract_percentage(text):
    """Extract numeric percentage from text like '10% Vitamin C'"""
    import re
    match = re.search(r'(\d+(?:\.\d+)?)\s*%', text)
    if match:
        return float(match.group(1))
    return None


def _extract_price_number(text):
    """Extract numeric price from text like '₹699'"""
    import re
    # Remove currency symbols and extract number
    match = re.search(r'[\d,]+', text.replace(',', ''))
    if match:
        return float(match.group(0))
    return None


def format_comparison_table(comparison_data, product_a, product_b):
    """
    Format comparison as HTML table.
    Useful for web display.
    """
    name_a = product_a.get('name', 'Product A')
    name_b = product_b.get('name', 'Product B')
    
    html = f'''
    <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
        <thead>
            <tr style="background: #667eea; color: white;">
                <th style="padding: 12px; text-align: left;">Feature</th>
                <th style="padding: 12px; text-align: left;">{name_a}</th>
                <th style="padding: 12px; text-align: left;">{name_b}</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;"><strong>Concentration</strong></td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['concentration']['product_a_value']}</td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['concentration']['product_b_value']}</td>
            </tr>
            <tr>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;"><strong>Skin Type</strong></td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['skin_type']['product_a_skin_type']}</td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['skin_type']['product_b_skin_type']}</td>
            </tr>
            <tr>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;"><strong>Price</strong></td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['price']['product_a_price']}</td>
                <td style="padding: 12px; border-bottom: 1px solid #ddd;">{comparison_data['price']['product_b_price']}</td>
            </tr>
        </tbody>
    </table>
    '''
    
    return html