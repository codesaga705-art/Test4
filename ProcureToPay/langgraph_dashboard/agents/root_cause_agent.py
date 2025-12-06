# root_cause_agent.py
from langgraph_dashboard import prompts
import llm_calling
from langchain_core.messages import AIMessage

async def root_cause_agent_node(state):
    """
    Perform root cause analysis using LLM.
    Uses both anomalies and forecast summaries for comprehensive analysis.
    """
    invoice_id = state.invoice_id
    anomalies_summary = state.anomalies_summary if state.anomalies_summary else "No anomalies detected"
    forecast = state.forecast if state.forecast else "No forecast available"
    anomaly_count = len(state.anomalies) if state.anomalies else 0
    
    prompt = prompts.root_cause_prompt.format(
        invoice_id=invoice_id,
        anomalies_summary=anomalies_summary,
        forecast=forecast,
        anomaly_count=anomaly_count
    )
    
    try:
        llm = llm_calling.get_llm()
        response = await llm.ainvoke([
            {"role": "user", "content": prompt}
        ])
        rca_result = response.content.strip()
    except Exception as e:
        print(f"Error in root cause analysis: {e}")
        rca_result = f"Root cause analysis failed: {str(e)}"
    
    return {
        "root_cause": rca_result,
        "messages": [AIMessage(content=f"Root Cause Analysis for Invoice {invoice_id}:\n{rca_result}")]
    }