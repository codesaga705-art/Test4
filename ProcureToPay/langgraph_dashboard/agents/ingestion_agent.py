from ..const import mcp_fetch_data_server_url
from ..get_mcp_tools import get_data_fetch_tools


async def ingestion_node(state):
    """
    Fetch all available data for the current invoice.
    Dynamically handles any tools returned by the MCP server.
    """

    
    mcp_url = mcp_fetch_data_server_url
    tools = await get_data_fetch_tools(mcp_url)
    
    invoice_id = state.invoice_id
    
    # Fetch data from all available tools
    fetched_data = {}
    for tool in tools:
        try:
            # Extract clean name (remove 'fetch_' prefix if present)
            clean_name = tool.name.replace("fetch_", "")
            
            # Invoke tool with invoice_id
            result = await tool.ainvoke({"invoice_id": invoice_id})
            fetched_data[clean_name] = result
            
        except Exception as e:
            print(f"Warning: Failed to fetch {tool.name} for invoice {invoice_id}: {e}")
            fetched_data[clean_name] = {}
    
    # Map to expected state keys
    return_state = {
        "po_data": fetched_data.get("po", {}),
        "gr_data": fetched_data.get("gr", {}),
        "invoice_data": fetched_data.get("invoice", {}),
        "historical_data": fetched_data.get("historical_data", {}),
        # "messages": [AIMessage(content=f"Data ingested for invoice {invoice_id}")]
    }
    
    # PRESERVE session-level ML analysis if it exists
    if state.ml_analysis_done:
        return_state.update({
            "anomalies": state.anomalies,
            "anomalies_summary": state.anomalies_summary,
            "forecast": state.forecast,
            "ml_analysis_done": True
        })
    
    return return_state