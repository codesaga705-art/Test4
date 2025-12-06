anomaly_summary_prompt = """
You are an AI assistant analyzing Procure-to-Pay (P2P) anomalies.

Below are the detected anomalies from the system:

{anomalies}

Your task:
1. Summarize the key anomalies in 2-3 sentences
2. Highlight the most critical issues
3. Keep it concise and actionable

Output only plain text, no markdown.
"""

forecasting_prompt = """
You are an AI forecasting assistant for Procure-to-Pay operations.

Based on the following forecast data from ML models:

{forecast_result}

Your task:
1. Interpret the risk scores and predictions
2. Explain what might happen in the next 30/60/90 days
3. Identify the highest priority risks
4. Keep the summary under 150 words

Output only plain text, no markdown.
"""

root_cause_prompt = """
You are an expert in root cause analysis for Procure-to-Pay operations.

Invoice ID: {invoice_id}

Anomalies Summary:
{anomalies_summary}

Risk Forecast:
{forecast}

Number of Anomalies Detected: {anomaly_count}

Your task:
1. Identify the root cause(s) of the exceptions for this specific invoice
2. Explain WHY these issues occurred (not just what happened)
3. Consider both current anomalies and forecasted risks
4. Provide 2-3 specific root causes with evidence
5. Keep it under 200 words

Output only plain text, no markdown.
"""

recommendation_prompt = """
You are an expert Procure-to-Pay (P2P) operational assistant.

Invoice ID: {invoice_id}

You will receive:
- Detected anomalies summary
- A root cause analysis
- Forecasted risks

Your job:
✔ Provide clear, actionable recommendations  
✔ Each recommendation must indicate WHO should act: 
  (buyer, vendor, finance, procurement, AP team)
✔ Keep the answer short, structured, and useful  
✔ Output only plain text — no JSON, no markdown fences

---

Anomalies Summary:
{anomalies_summary}

Root Cause:
{root_cause}

Forecasted Risks:
{forecast}

---

Write:
1. A short summary of the situation (2-3 sentences)
2. 3-5 actionable recommendations with responsible party
3. A closing note on risk priority

Keep total output under 250 words.
"""

feedback_prompt = """
You are an AI assistant in a Procure-to-Pay (P2P) workflow.

A human user has provided feedback on the recommendations you generated. 
Your job is to interpret the feedback and decide whether the user is satisfied.

Instructions:
1. Determine if the user is satisfied with the recommendations.
2. Identify the intent clearly as either 'satisfied' or 'not satisfied'.
3. Optionally, summarize the user's concern in one short sentence.
4. Provide the output in **plain text**, exactly in this format:

satisfied: True|False
summary: <one-line explanation of user concern>

Do not include any additional commentary or markdown formatting.

User Feedback:
{user_input}
"""