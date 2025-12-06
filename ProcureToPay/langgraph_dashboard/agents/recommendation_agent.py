# recommendation_agent.py
from langgraph_dashboard import prompts
import llm_calling
from langchain_core.messages import AIMessage


async def recommendation_node(state):
    """
    Generate recommendations based on summaries only.
    This keeps the LLM context clean and focused.
    """
    invoice_id = state.invoice_id
    root_cause = state.root_cause if state.root_cause else "No root cause identified"
    forecast = state.forecast if state.forecast else "No forecast available"
    anomalies_summary = state.anomalies_summary if state.anomalies_summary else "No anomalies detected"

    # Build concise prompt with only summaries
    prompt = prompts.recommendation_prompt.format(
        invoice_id=invoice_id,
        root_cause=root_cause,
        forecast=forecast,
        anomalies_summary=anomalies_summary
    )

    try:
        llm = llm_calling.get_llm()
        response = await llm.ainvoke([
            {"role": "user", "content": prompt}
        ])
        recommendations = response.content.strip()
    except Exception as e:
        print(f"Error generating recommendations: {e}")
        recommendations = f"Failed to generate recommendations: {str(e)}"

    return {
        "recommendations": recommendations,
        "messages": [AIMessage(content=f"Recommendations for Invoice {invoice_id}:\n{recommendations}")]
    }