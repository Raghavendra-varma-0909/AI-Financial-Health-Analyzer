import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_financial_insights(summary: dict):
    """
    Generate AI insights and recommendations from financial summary
    """

    try:
        prompt = f"""
        You are a financial analyst for SMEs.

        Given this financial summary:
        {summary}

        Provide:
        1. 3 clear financial insights
        2. 3 actionable recommendations

        Respond in simple bullet points.
        """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            max_output_tokens=300
        )

        text = response.output_text.strip()

        insights = []
        recommendations = []

        for line in text.split("\n"):
            if "recommend" in line.lower():
                recommendations.append(line.strip("-• "))
            else:
                insights.append(line.strip("-• "))

        return {
            "insights": insights[:3],
            "recommendations": recommendations[:3]
        }

    except Exception as e:
        print("LLM ERROR:", e)
        return {
            "insights": ["AI analysis temporarily unavailable."],
            "recommendations": ["Please try again later."]
        }
