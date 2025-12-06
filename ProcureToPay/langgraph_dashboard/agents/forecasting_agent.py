# forecasting_agent.py
from langgraph_dashboard import prompts
import llm_calling
from langchain_core.messages import AIMessage
from ..const import mcp_run_ml_tools_server_url
from ..get_mcp_tools import get_data_fetch_tools


async def forecast_node(state):
    """
    Forecast risks using ML tools.
    This runs only once per session.
    """
    mcp_url = mcp_run_ml_tools_server_url
    tools = await get_data_fetch_tools(mcp_url)
    
    # Find the forecasting tool
    tool_to_invoke = None
    for tool in tools:
        if tool.name == "run_risk_forecasting":
            tool_to_invoke = tool
            break

    if not tool_to_invoke:
        return {
            "forecast": "No forecasting tool available",
            "messages": [AIMessage(content="Error: Forecasting tool not available")],
            "ml_analysis_done": True  # Mark as done even on error
        }

    # Prepare data for forecasting
    try:
        forecast_result = await tool_to_invoke.ainvoke({
            "root_cause": state.root_cause if state.root_cause else "",
            "anomalies": state.anomalies if state.anomalies else [],
            "historical_data": state.historical_data if state.historical_data else {}
        })
    except Exception as e:
        print(f"Error in risk forecasting: {e}")
        return {
            "forecast": f"Risk forecasting failed: {str(e)}",
            "messages": [AIMessage(content=f"Error during forecasting: {str(e)}")],
            "ml_analysis_done": True
        }

    # Generate forecast summary using LLM
    prompt = prompts.forecasting_prompt.format(
        forecast_result=forecast_result
    )

    try:
        llm = llm_calling.get_llm()
        response = await llm.ainvoke([
            {"role": "user", "content": prompt}
        ])
        forecast_summary = response.content.strip()
    except Exception as e:
        print(f"Error generating forecast summary: {e}")
        forecast_summary = f"Forecast result: {forecast_result}. LLM summary generation failed: {str(e)}"

    return {
        "forecast": forecast_summary,
        "messages": [AIMessage(content=f"Forecast Summary:\n{forecast_summary}")],
        # "ml_analysis_done": True  # Mark ML analysis as complete
    }