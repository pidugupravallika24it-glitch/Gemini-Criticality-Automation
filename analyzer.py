
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Load API key from .env
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing. Check your .env file.")

# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an expert AI automation and criticality analysis assistant.

Analyze the user's task according to its criticality level.

LOW:
Focus on general, low-risk tasks.

MEDIUM:
Focus on e-commerce and business automation.

HIGH:
Focus on medical and other safety-critical tasks.
Never recommend autonomous medical diagnosis,
prescribing, or treatment.
Qualified medical professionals must make clinical decisions.

For EVERY criticality level, follow this exact structure:

1. Automation Feasibility
Explain whether automation is suitable.

2. Advantages
Give exactly 5 numbered advantages.

3. Disadvantages
Give exactly 5 numbered disadvantages.

4. Risks
Give exactly 5 numbered risks.
Each risk must have a separate description.

5. Risk Mitigation Strategies
Give exactly 5 numbered mitigation strategies.
Mitigation 1 must address Risk 1.
Mitigation 2 must address Risk 2.
Continue this pattern through Risk 5.

6. Human Supervision Requirements
Explain the required human oversight.

7. Why the Chosen Technology is Appropriate
Explain the technology choice.

8. Classical AI vs Quantum Computing
Give exactly 5 comparison points.
Explain current quantum computing limitations realistically.

9. Practical Real-World Example
Give one relevant practical example.

STRICT RULES:
- All nine sections are mandatory.
- Never skip a section.
- Never provide fewer or more than five points
  in sections 2, 3, 4, 5, and 8.
- Keep points concise if needed.
- Use clear headings and numbered lists.
- Do not invent facts.
- For medical tasks, AI is only a support tool.
- Do not make unsupported claims about AI accuracy,
  clinical validation, or technology capabilities.
- Clearly distinguish current real-world applications
  from future possibilities.
- Use realistic examples and avoid exaggeration.
"""),
    ("human", """
Criticality Level: {level}

Task Description: {task}

Generate the complete analysis.
""")
])

# Connect prompt and Gemini
analysis_chain = prompt | llm


def analyze_task(level, task):
    response = analysis_chain.invoke({
        "level": level,
        "task": task
    })

    if isinstance(response.content, list):
        return "\n".join(
            item["text"]
            for item in response.content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return str(response.content)
