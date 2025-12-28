# Multi-Agent Content Generation System

**Kasparro Assignment - Applied AI Engineer Role**

A production-grade multi-agent system that generates structured content pages using Google Gemini AI. Built with modular architecture, reusable logic blocks, and clean orchestration patterns.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Features](#features)
4. [System Requirements](#system-requirements)
5. [Installation](#installation)
6. [Project Structure](#project-structure)
7. [Input Data Format](#input-data-format)
8. [Output Data Format](#output-data-format)
9. [Usage](#usage)
10. [Web Interface](#web-interface)
11. [Agent Descriptions](#agent-descriptions)
12. [Screenshots](#screenshots)
13. [Configuration](#configuration)
14. [Deployment](#deployment)
15. [Troubleshooting](#troubleshooting)
16. [Contributing](#contributing)
17. [License](#license)

---

## Project Overview

This multi-agent system automatically generates structured content pages for product information. The system employs specialized AI agents that work together to create FAQ pages, detailed product descriptions, comparative analyses, and comprehensive question datasets.

### Key Capabilities

- Automated question generation from product specifications
- AI-powered FAQ creation with contextual answers
- Detailed product description pages with structured benefits
- Comparative analysis between multiple products
- Web-based visualization dashboard
- JSON output for easy integration

---

## Architecture

### Core Components

1. **Workflow Orchestrator**: Coordinates the execution flow between all agents
2. **Specialized Agents**: Six independent agents, each handling a specific task
3. **Logic Blocks**: Reusable components for common operations (LLM client, benefit extraction, answer generation)
4. **Templates**: Structured output formats for each page type
5. **Web Interface**: Flask-based visualization dashboard

### Design Principles

- **Single Responsibility Principle**: Each agent has one clear purpose
- **Separation of Concerns**: Logic blocks are independent and reusable
- **Template Pattern**: Consistent output structure across all generated content
- **Dependency Injection**: Components are loosely coupled for easy testing

---

## Features

- Automated question generation across 5 categories (Informational, Safety, Usage, Purchase, Comparison)
- AI-powered FAQ creation with 5 contextual Q&A pairs
- Detailed product description pages with 3-paragraph narratives
- Side-by-side product comparison with analysis and recommendations
- Web-based visualization dashboard with multiple views
- JSON output format for API integration
- Extensible architecture for adding new agents
- Template-based output formatting
- Modular logic blocks for code reuse

---

## System Requirements

### Software Requirements

- Python 3.8 or higher
- Ollama (for local LLM inference)
- Git (for version control)

### Python Dependencies

```
requests>=2.31.0
flask>=3.0.0
```

### Hardware Requirements

- **RAM**: Minimum 8GB (16GB recommended for optimal performance)
- **Disk Space**: 10GB free space for model storage
- **CPU**: Multi-core processor recommended
- **GPU**: Optional, but improves LLM inference speed

---

## Installation

### Step 1: Install Ollama

Download and install Ollama from the official website:

**Windows/Mac/Linux:**

```bash
# Visit https://ollama.ai and download the installer
# Or use the following command on Linux/Mac:
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Download the Llama 3.2 Model

```bash
ollama pull llama3.2
```

Verify the model is installed:

```bash
ollama list
```

### Step 3: Clone the Repository

```bash
git clone https://github.com/yourusername/multi-agent-content-generation.git
cd multi-agent-content-generation
```

### Step 4: Create Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Start Ollama Service

Open a separate terminal window and run:

```bash
ollama serve
```

Keep this terminal running while using the system.

---

## Project Structure

```
multi-agent-content-generation/
│
├── agents/                          # Specialized agent implementations
│   ├── __init__.py
│   ├── base_agent.py               # Abstract base class for all agents
│   ├── parser_agent.py             # Parses input JSON data
│   ├── question_generator_agent.py # Generates questions from product data
│   ├── faq_agent.py                # Creates FAQ pages with answers
│   ├── product_page_agent.py       # Generates product description pages
│   └── comparison_agent.py         # Creates product comparison analysis
│
├── logic_blocks/                    # Reusable logic components
│   ├── __init__.py
│   ├── llm_client.py               # Ollama API client wrapper
│   ├── answer_generator.py         # Answer generation logic
│   ├── benefits_extractor.py       # Product benefit extraction
│   └── comparison_logic.py         # Comparison analysis algorithms
│
├── templates/                       # Output templates
│   ├── __init__.py
│   ├── faq_template.py             # FAQ page structure
│   ├── product_template.py         # Product page structure
│   └── comparison_template.py      # Comparison page structure
│
├── orchestrator/                    # Workflow coordination
│   ├── __init__.py
│   └── workflow.py                 # Main workflow orchestrator
│
├── data/                            # Input data directory
│   └── input_product.json          # Product information input
│
├── output/                          # Generated output files
│   ├── questions.json              # Generated questions (15 items)
│   ├── faq.json                    # FAQ page with 5 Q&As
│   ├── product_page_1.json         # Product 1 description
│   ├── product_page_2.json         # Product 2 description
│   └── comparison_page.json        # Product comparison analysis
│
├── web_app/                         # Web visualization interface
│   ├── __init__.py
│   ├── app.py                      # Flask application
│   ├── templates/
│   │   └── index.html              # Dashboard HTML template
│   └── static/
│       └── style.css               # Dashboard styles
│
├── screenshots/                     # Documentation screenshots
│   ├── faq_page_1.png              # FAQ page view 1
│   ├── faq_page_2.png              # FAQ page view 2
│   ├── product_page_1.png          # Product page view 1
│   ├── product_page_2.png          # Product page view 2
│   ├── comparison_page_1.png       # Comparison page view 1
│   ├── comparison_page_2.png       # Comparison page view 2
│   ├── questions_page_1.png        # Questions page view 1
│   └── questions_page_2.png        # Questions page view 2
│
├── main.py                          # CLI entry point
├── requirements.txt                 # Python dependencies
├── README.md                        # Project documentation
└── .gitignore                       # Git ignore rules
```

---

## Input Data Format

The system accepts product information in JSON format located at `data/input_product.json`.

### Input Schema

```json
{
  "products": [
    {
      "name": "string",              // Product name
      "concentration": "string",      // Active ingredient concentration
      "skin_type": "string",          // Target skin types
      "key_ingredients": "string",    // Comma-separated ingredient list
      "benefits": "string",           // Product benefits
      "how_to_use": "string",         // Usage instructions
      "side_effects": "string",       // Known side effects
      "price": "string"               // Product price
    }
  ]
}
```

### Example Input

```json
{
  "products": [
    {
      "name": "GlowBoost Vitamin C Serum",
      "concentration": "10% Vitamin C",
      "skin_type": "Oily, Combination",
      "key_ingredients": "Vitamin C, Hyaluronic Acid",
      "benefits": "Brightening, Fades dark spots",
      "how_to_use": "Apply 2–3 drops in the morning before sunscreen",
      "side_effects": "Mild tingling for sensitive skin",
      "price": "₹699"
    },
    {
      "name": "RadiantGlow Vitamin C Plus",
      "concentration": "15% Vitamin C",
      "skin_type": "All skin types",
      "key_ingredients": "Vitamin C, Vitamin E, Ferulic Acid",
      "benefits": "Anti-aging, Brightening, Collagen boost",
      "how_to_use": "Apply 3–4 drops in the evening after cleansing",
      "side_effects": "May cause irritation on very sensitive skin",
      "price": "₹899"
    }
  ]
}
```

---

## Output Data Format

The system generates five structured JSON files in the `output/` directory.

### 1. Questions Output (`questions.json`)

Contains 15 generated questions across 5 categories.

```json
[
  {
    "category": "Informational",
    "question": "What is this product?"
  },
  {
    "category": "Informational",
    "question": "What are the ingredients?"
  },
  {
    "category": "Informational",
    "question": "What skin types?"
  },
  {
    "category": "Safety",
    "question": "Any side effects?"
  },
  {
    "category": "Safety",
    "question": "Safe for sensitive skin?"
  },
  {
    "category": "Safety",
    "question": "Safe during pregnancy?"
  },
  {
    "category": "Usage",
    "question": "How to apply?"
  },
  {
    "category": "Usage",
    "question": "When to use?"
  },
  {
    "category": "Usage",
    "question": "Use with other products?"
  },
  {
    "category": "Purchase",
    "question": "What's the price?"
  },
  {
    "category": "Purchase",
    "question": "Where to buy?"
  },
  {
    "category": "Purchase",
    "question": "Money-back guarantee?"
  },
  {
    "category": "Comparison",
    "question": "Compare to others?"
  },
  {
    "category": "Comparison",
    "question": "What makes it unique?"
  },
  {
    "category": "Comparison",
    "question": "Is concentration effective?"
  }
]
```

**Categories:**

- Informational (3 questions)
- Safety (3 questions)
- Usage (3 questions)
- Purchase (3 questions)
- Comparison (3 questions)

### 2. FAQ Output (`faq.json`)

Contains 5 questions with AI-generated answers.

```json
{
  "page_type": "FAQ",
  "title": "GlowBoost Vitamin C Serum - Frequently Asked Questions",
  "product_name": "GlowBoost Vitamin C Serum",
  "questions": [
    {
      "id": 1,
      "question": "What is this product?",
      "category": "Informational",
      "answer": "This product is the GlowBoost Vitamin C Serum, a skincare serum that contains 10% vitamin C and hyaluronic acid to help brighten the complexion and fade dark spots. It is suitable for oily and combination skin types and can be used morning daily before sunscreen, with mild tingling being a possible side effect in sensitive skin. The price of this serum is approximately ₹699."
    },
    {
      "id": 2,
      "question": "Any side effects?",
      "category": "Safety",
      "answer": "The GlowBoost Vitamin C Serum may cause mild tingling sensations on sensitive skin due to its high concentration of Vitamin C. However, this side effect is generally temporary and should subside within a short period after application. If you experience persistent or severe discomfort, discontinue use and consult with a dermatologist if necessary."
    },
    {
      "id": 3,
      "question": "How to apply?",
      "category": "Usage",
      "answer": "To apply the GlowBoost Vitamin C Serum, simply apply 2-3 drops to your face and neck in the morning before applying sunscreen. This helps maximize the serum's brightening and skin-brightening benefits throughout the day. It is recommended for oily and combination skin types."
    },
    {
      "id": 4,
      "question": "What's the price?",
      "category": "Purchase",
      "answer": "The price of the GlowBoost Vitamin C Serum is ₹699. This product is suitable for oily and combination skin types, targeting brightening effects and fading dark spots. It's available in two to three drops per application, with mild tingling as a possible side effect for sensitive skin."
    },
    {
      "id": 5,
      "question": "Compare to others?",
      "category": "Comparison",
      "answer": "The GlowBoost Vitamin C Serum is a popular choice among those with oily and combination skin types. Its high concentration of 10% Vitamin C helps brighten the complexion and fade dark spots, making it an effective product for individuals seeking to even out their skin tone. Considering its price point of ₹699, this serum offers great value for its benefits and is suitable for those with sensitive skin who experience mild tingling."
    }
  ],
  "total_questions": 5,
  "generated_at": "2025-12-28T18:46:47.327505"
}
```

### 3. Product Page Output (`product_page_1.json`)

Detailed product description with structured information.

```json
{
  "page_type": "Product Description",
  "title": "GlowBoost Vitamin C Serum",
  "product_id": "GLOW_VIT_001",
  "description": "Introducing GlowBoost Vitamin C Serum, the ultimate solution for radiant, glowing skin. This potent serum is specifically formulated to address the unique skin concerns of oily and combination skin types, providing a brighter, more even-toned complexion that's perfect for everyday wear. With its concentrated 10% Vitamin C formula, this serum tackles dark spots and hyperpigmentation, leaving your skin looking smoother and more luminous. Whether you're looking to reduce the appearance of acne scars or fine lines, GlowBoost is the perfect choice.\n\nAt its core, GlowBoost Vitamin C Serum works by harnessing the incredible power of Vitamin C, one of the most potent antioxidants in nature. When paired with Hyaluronic Acid, this serum creates a synergistic effect that helps to plump and firm the skin, while also providing unparalleled brightening benefits. As the serum absorbs into the skin, it helps to fade dark spots and hyperpigmentation, revealing a more radiant and even-toned complexion. This is made possible by the serum's ability to penetrate deep into the skin, addressing the root causes of dullness and discoloration.\n\nWith consistent use, you can expect to see significant improvements in your skin's texture and tone. Many customers have reported a noticeable reduction in dark spots and acne scars, as well as an overall increase in skin brightness and radiance. By incorporating GlowBoost Vitamin C Serum into your daily skincare routine, you'll be on your way to achieving the glowing, healthy-looking complexion you've always wanted. With its affordable price point of ₹699, this serum is a smart investment for anyone looking to take their skincare to the next level.",
  "specifications": {
    "concentration": "10% Vitamin C",
    "skin_type": "Oily, Combination",
    "key_ingredients": "Vitamin C, Hyaluronic Acid",
    "benefits_summary": "Brightening, Fades dark spots",
    "usage": "Apply 2–3 drops in the morning before sunscreen",
    "side_effects": "Mild tingling for sensitive skin",
    "price": "₹699"
  },
  "generated_at": "2025-12-28T18:46:56.545314"
}
```

### 4. Product Page Output (`product_page_2.json`)

```json
{
  "page_type": "Product Description",
  "title": "RadiantGlow Vitamin C Plus",
  "product_id": "RADI_VIT_001",
  "description": "Introducing RadiantGlow Vitamin C Plus, a powerful skincare serum that harnesses the potent antioxidant properties of vitamin C to reveal a brighter, more radiant complexion. This concentrated formula is specifically designed for all skin types, making it an excellent addition to any skincare routine. By addressing concerns such as fine lines, uneven tone, and lackluster texture, RadiantGlow Vitamin C Plus helps to unlock a smoother, more luminous glow. With its unique blend of ingredients, this serum sets the stage for a transformative skincare journey.\n\nAt the heart of RadiantGlow Vitamin C Plus lies a potent trio of antioxidants: vitamin C, vitamin E, and ferulic acid. These potent compounds work synergistically to neutralize free radicals, stimulate collagen production, and enhance skin elasticity, resulting in a more youthful and radiant appearance. By boosting collagen synthesis, these ingredients help to plump and firm the skin, reducing the visible signs of aging such as fine lines and wrinkles. As the serum works its magic, your skin will begin to glow with an otherworldly luminosity.\n\nAs you experience the transformative power of RadiantGlow Vitamin C Plus for yourself, you'll be amazed by the dramatic improvements in your skin's radiance and overall appearance. With regular use, expect to see a noticeable brightening effect, as dark spots and hyperpigmentation fade away. Your skin will look smoother, more even-toned, and supple, with an unmistakable glow that leaves you feeling confident and radiant. By incorporating RadiantGlow Vitamin C Plus into your daily skincare routine, you'll be on your way to unlocking a brighter, more youthful complexion that's truly radiant from the inside out.",
  "specifications": {
    "concentration": "15% Vitamin C",
    "skin_type": "All skin types",
    "key_ingredients": "Vitamin C, Vitamin E, Ferulic Acid",
    "benefits_summary": "Anti-aging, Brightening, Collagen boost",
    "usage": "Apply 3–4 drops in the evening after cleansing",
    "side_effects": "May cause irritation on very sensitive skin",
    "price": "₹899"
  },
  "generated_at": "2025-12-28T18:47:06.059001"
}
```

### 5. Comparison Page Output (`comparison_page.json`)

Detailed side-by-side product comparison.

```json
{
  "page_type": "Product Comparison",
  "title": "GlowBoost Vitamin C Serum vs RadiantGlow Vitamin C Plus",
  "product_a": {
    "name": "GlowBoost Vitamin C Serum",
    "concentration": "10% Vitamin C",
    "skin_type": "Oily, Combination",
    "ingredients": "Vitamin C, Hyaluronic Acid",
    "benefits": "Brightening, Fades dark spots",
    "usage": "Apply 2–3 drops in the morning before sunscreen",
    "side_effects": "Mild tingling for sensitive skin",
    "price": "₹699"
  },
  "product_b": {
    "name": "RadiantGlow Vitamin C Plus",
    "concentration": "15% Vitamin C",
    "skin_type": "All skin types",
    "ingredients": "Vitamin C, Vitamin E, Ferulic Acid",
    "benefits": "Anti-aging, Brightening, Collagen boost",
    "usage": "Apply 3–4 drops in the evening after cleansing",
    "side_effects": "May cause irritation on very sensitive skin",
    "price": "₹899"
  },
  "detailed_comparison": {
    "concentration": {
      "product_a_value": "10% Vitamin C",
      "product_b_value": "15% Vitamin C",
      "analysis": "RadiantGlow Vitamin C Plus has a higher concentration (15%) compared to GlowBoost (10%), which may provide more intensive results but could also increase the risk of irritation for sensitive skin."
    },
    "ingredients": {
      "common_ingredients": ["Vitamin C"],
      "unique_to_a": ["Hyaluronic Acid"],
      "unique_to_b": ["Vitamin E", "Ferulic Acid"],
      "analysis": "Both products share Vitamin C as the primary active ingredient. GlowBoost adds Hyaluronic Acid for hydration, while RadiantGlow includes Vitamin E and Ferulic Acid for enhanced antioxidant protection and stability."
    },
    "skin_type": {
      "product_a_value": "Oily, Combination",
      "product_b_value": "All skin types",
      "analysis": "GlowBoost is specifically formulated for oily and combination skin, while RadiantGlow is suitable for all skin types, offering broader applicability."
    },
    "price": {
      "product_a_value": "₹699",
      "product_b_value": "₹899",
      "price_difference": "₹200",
      "analysis": "GlowBoost is ₹200 cheaper than RadiantGlow, making it more budget-friendly while RadiantGlow offers additional ingredients and higher concentration for the premium price."
    }
  },
  "comparison_analysis": "When comparing these two vitamin C serums, several key differences emerge that can help guide your purchasing decision. GlowBoost Vitamin C Serum offers a solid 10% concentration that's specifically tailored for oily and combination skin types, making it an excellent choice for those dealing with excess sebum production. Its inclusion of Hyaluronic Acid provides essential hydration while the Vitamin C works to brighten and fade dark spots. At ₹699, it represents excellent value for money, especially for those new to vitamin C serums or working with a tighter budget.\n\nRadiantGlow Vitamin C Plus, on the other hand, positions itself as a more premium option with its 15% Vitamin C concentration and sophisticated blend of antioxidants. The addition of Vitamin E and Ferulic Acid not only enhances the stability and effectiveness of the Vitamin C but also provides comprehensive anti-aging benefits through collagen stimulation. This serum's formulation for all skin types makes it more versatile, though the higher concentration and additional actives come with a slightly increased risk of irritation for very sensitive skin.\n\nUltimately, the choice between these two products depends on your specific skin concerns, budget, and experience with vitamin C products. If you're looking for targeted treatment for oily or combination skin with a focus on brightening and spot-fading at an accessible price point, GlowBoost is an excellent choice. However, if you're seeking more comprehensive anti-aging benefits, have experience with vitamin C serums, and don't mind investing an extra ₹200 for higher concentration and enhanced antioxidant protection, RadiantGlow Vitamin C Plus would be the better option.",
  "recommendations": {
    "for_beginners": "GlowBoost Vitamin C Serum - Lower concentration (10%) is gentler for those new to vitamin C",
    "for_experienced_users": "RadiantGlow Vitamin C Plus - Higher concentration (15%) with additional antioxidants",
    "for_budget_conscious": "GlowBoost Vitamin C Serum - Better value at ₹699",
    "for_sensitive_skin": "GlowBoost Vitamin C Serum - Lower concentration reduces irritation risk",
    "for_anti_aging": "RadiantGlow Vitamin C Plus - Enhanced formula with collagen-boosting properties",
    "for_oily_skin": "GlowBoost Vitamin C Serum - Specifically formulated for oily and combination skin"
  },
  "winner": "Both products have distinct strengths. GlowBoost wins on value and skin-type specificity, while RadiantGlow wins on concentration and comprehensive benefits.",
  "generated_at": "2025-12-28T18:47:11.037427"
}
```

---

## Usage

### Running the Multi-Agent System

**1. Ensure Ollama service is running:**

```bash
ollama serve
```

**2. Activate the virtual environment:**

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

**3. Run the main workflow:**

```bash
python main.py
```

### Expected Console Output

```
Starting Multi-Agent Workflow...

[ParserAgent] Initialized
[QuestionGeneratorAgent] Initialized
[FAQAgent] Initialized
[ProductPageAgent] Initialized
[ComparisonAgent] Initialized

============================================================
MULTI-AGENT WORKFLOW STARTED
============================================================

Step 1: Loading and parsing product data...
[ParserAgent] Starting to parse product data...
[ParserAgent] Successfully parsed: GlowBoost Vitamin C Serum
[ParserAgent] Starting to parse product data...
[ParserAgent] Successfully parsed: RadiantGlow Vitamin C Plus
✓ Parsed 2 product(s)

Step 2: Generating questions...
[QuestionGeneratorAgent] Generating 15 questions...
[QuestionGeneratorAgent] Generated 15 questions
✓ Generated 15 questions

Step 3: Creating FAQ page...
[FAQAgent] Creating FAQ page...
[FAQAgent] Generating answer 1/5...
[FAQAgent] Generating answer 2/5...
[FAQAgent] Generating answer 3/5...
[FAQAgent] Generating answer 4/5...
[FAQAgent] Generating answer 5/5...
[FAQAgent] FAQ page complete!
✓ FAQ created with 5 Q&As

Step 4: Creating product pages...
[ProductPageAgent] Creating product description page...
[ProductPageAgent] Extracting product benefits...
[ProductPageAgent] Generating product description...
[ProductPageAgent] Product page complete!
✓ Created 2 product page(s)

Step 5: Creating comparison page...
[ComparisonAgent] Creating comparison page...
[ComparisonAgent] Running comparison analysis...
[ComparisonAgent] Comparison page complete!
✓ Comparison: GlowBoost Vitamin C Serum vs RadiantGlow Vitamin C Plus

============================================================
WORKFLOW COMPLETE
============================================================

✓ Saved: output/questions.json
✓ Saved: output/faq.json
✓ Saved: output/product_page_1.json
✓ Saved: output/product_page_2.json
✓ Saved: output/comparison_page.json

All outputs saved successfully!

SUCCESS! All pages generated.

Want to view results in a web browser?
Run: python web_app/app.py
Then open: http://localhost:5000
```

---

## Web Interface

The system includes a Flask-based web dashboard for visualizing generated content.

### Starting the Web Server

```bash
python web_app/app.py
```

### Accessing the Dashboard

Open your browser and navigate to:

```
http://localhost:5000
```

### Dashboard Features

- **FAQ Page Tab**: View all frequently asked questions with answers
- **Product Page Tab**: Browse detailed product descriptions
- **Comparison Page Tab**: Side-by-side product comparison
- **All Questions Tab**: Complete list of 15 generated questions
- **Download Buttons**: Export any page as JSON

### API Endpoints

The web application exposes the following endpoints:

- `GET /`: Main dashboard interface
- `GET /api/data`: Returns all generated JSON data

**Example API Response:**

```json
{
  "success": true,
  "faq": { /* FAQ data */ },
  "product": { /* Product data */ },
  "comparison": { /* Comparison data */ },
  "questions": [ /* Questions array */ ]
}
```

---

## Agent Descriptions

### 1. ParserAgent

**Responsibility**: Parse and validate input JSON data

**Input**: Raw JSON from `data/input_product.json`

**Output**: Validated product objects with assigned IDs

**Process**:
1. Load JSON file
2. Validate schema
3. Assign unique product IDs
4. Return structured product objects

### 2. QuestionGeneratorAgent

**Responsibility**: Generate 15 diverse questions across 5 categories

**Input**: Product data objects

**Output**: Array of question objects with categories

**Process**:
1. Analyze product specifications
2. Generate 3 questions per category using LLM
3. Ensure question diversity
4. Return categorized questions

### 3. FAQAgent

**Responsibility**: Create FAQ page with answers

**Input**: Questions array and product data

**Output**: FAQ JSON with 5 Q&A pairs

**Process**:
1. Select top 5 questions (one per category)
2. Generate contextual answers using LLM
3. Format as FAQ structure
4. Return complete FAQ object

### 4. ProductPageAgent

**Responsibility**: Generate detailed product descriptions

**Input**: Single product data object

**Output**: Product page JSON with structured content

**Process**:
1. Extract and elaborate benefits
2. Generate 3-paragraph description
3. Structure specifications
4. Format usage guide
5. Return complete product page

### 5. ComparisonAgent

**Responsibility**: Create product comparison analysis

**Input**: Two product data objects

**Output**: Comparison page JSON with analysis

**Process**:
1. Compare concentrations
2. Analyze ingredients (common and unique)
3. Compare skin type compatibility
4. Analyze pricing
5. Generate overall LLM analysis
6. Create recommendations
7. Return complete comparison

### 6. BaseAgent

**Responsibility**: Abstract base class enforcing agent structure

**Features**:
- Consistent logging interface
- Abstract process() method requirement
- Single responsibility enforcement

---

## Screenshots

The `screenshots/` folder should be located in the **project root directory** at the same level as `main.py`, `README.md`, and the `agents/` folder.

### Screenshot Location Structure

```
Kasparro-Agentic-Dhanush-P/
├── multi-agent-content-generation/
│   └── screenshots/                 # Screenshots folder location
│       ├── faq_page_1.png
│       ├── faq_page_2.png
│       ├── product_page_1.png
│       ├── product_page_2.png
│       ├── comparison_page_1.png
│       ├── comparison_page_2.png
│       ├── questions_page_1.png
│       └── questions_page_2.png
├── agents/
├── logic_blocks/
├── main.py
└── README.md
```

### Required Screenshots

**FAQ Page (2 screenshots):**

1. **faq_page_1.png**: Full FAQ page view showing at least 3 Q&A pairs with category badges
2. **faq_page_2.png**: Close-up of individual FAQ items showing answer formatting and styling

**Product Page (2 screenshots):**

1. **product_page_1.png**: Product title, full description paragraphs, and beginning of specifications
2. **product_page_2.png**: Specifications grid showing all product details in organized format

**Comparison Page (2 screenshots):**

1. **comparison_page_1.png**: Side-by-side product cards with basic information
2. **comparison_page_2.png**: Comparison analysis section with detailed recommendations

### Screenshot Guidelines

**To capture screenshots for documentation:**

1. **Browser Setup**: Use Chrome or Firefox at 100% zoom
2. **Resolution**: Minimum 1280x800 pixels
3. **Format**: PNG format
4. **Content**: Ensure all text is readable and UI elements are clearly visible

---

### Web Interface Screenshots

#### FAQ Page

The FAQ page displays frequently asked questions with AI-generated answers, organized by category.

![FAQ Page - Full View](multi-agent-content-generation/screenshots/faq_page_1.png)
*FAQ page showing questions organized by category with detailed answers*

![FAQ Page - Detail View](multi-agent-content-generation/screenshots/faq_page_2.png)
*FAQ page displaying answer content and category badges*

#### Product Page

The product page shows detailed product descriptions with specifications and benefits.

![Product Page - Overview](multi-agent-content-generation/screenshots/product_page_1.png)
*Product page displaying product title, description, and key specifications*

![Product Page - Specifications](multi-agent-content-generation/screenshots/product_page_2.png)
*Product page showing detailed specifications in structured format*

#### Comparison Page

The comparison page provides side-by-side analysis of two products.

![Comparison Page - Products](multi-agent-content-generation/screenshots/comparison_page_1.png)
*Comparison page showing side-by-side product information cards*

![Comparison Page - Analysis](multi-agent-content-generation/screenshots/comparison_page_2.png)
*Comparison page displaying detailed comparison analysis and recommendations*

---