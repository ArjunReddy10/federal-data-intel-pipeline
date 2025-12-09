from sqlalchemy.orm import Session
from ..config import settings
from .analytics import get_summary_metrics, get_recent_trends
from ..utils.logging_utils import get_logger

logger = get_logger(__name__)

# If you don't want to use OpenAI yet, you can leave OPENAI_API_KEY empty.
try:
    import openai
except ImportError:  # so tests still run without it
    openai = None


def generate_daily_report(db: Session) -> dict:
    metrics = get_summary_metrics(db)
    trends = get_recent_trends(db, days=7)

    summary_text = (
        "LLM summary is disabled. "
        "Set OPENAI_API_KEY and install openai to enable it."
    )

    if openai is not None and settings.OPENAI_API_KEY:
        try:
            openai.api_key = settings.OPENAI_API_KEY
            prompt = f"""
You are a federal data analyst. Summarize this operational data.

Metrics:
{metrics}

Recent trends:
{trends}

Highlight key risks, anomalies, and recommended actions.
"""
            completion = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert federal data analyst.",
                    },
                    {"role": "user", "content": prompt},
                ],
            )
            summary_text = completion.choices[0].message["content"]
        except Exception as e:
            logger.error("Error generating LLM report: %s", e)
            summary_text = f"Report generation failed: {e}"

    return {
        "metrics": metrics,
        "trends": trends,
        "summary": summary_text,
    }