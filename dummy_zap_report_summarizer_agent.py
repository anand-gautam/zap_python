import json
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Zap JSON Analyzer")

@mcp.tool()
def summarize_zap_report(report_path: str) -> str:
    """
    Summarizes a ZAP JSON report by extracting key findings and statistics.

    Args:
        report_path (str): The file path to the ZAP JSON report.
    """
    if not os.path.exists(report_path):
        return f"Error: Report file '{report_path}' does not exist."

    with open(report_path, "r") as f:
        data = json.load(f)

    sites = data.get("site", [])
    summary = []
    for site in sites:
        alerts = site.get("alerts", [])
        for alert in alerts:
            summary.append({
                "name": alert.get("name"),
                "risk": alert.get("risk"),
                "description": alert.get("desc")[:200] + "...",
            })
    return json.dumps(summary, indent=2)

if __name__ == "__main__":
    mcp.run()