import json
from datetime import datetime
from collections import defaultdict

def generate_json_executive_summary():
    """Generate executive summary from ZAP JSON report."""

    json_file = "reports/zap_passive_scan_report.json"
    output_file = "reports/executive_summary.txt"

    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Extract report metadata
    report_name = data.get('@programName', 'ZAP')
    report_version = data.get('@version', 'Unknown')
    report_generated = data.get('@generated', 'Unknown')

    # Extract insights
    insights = data.get('insights', [])
    insights_by_level = defaultdict(list)
    for insight in insights:
        level = insight.get('level', 'Unknown')
        insights_by_level[level].append(insight)

    # Extract sites
    sites = data.get('site', [])
    total_alerts = 0
    alerts_by_risk = defaultdict(int)

    for site in sites:
        site_alerts = site.get('alerts', [])
        for alert in site_alerts:
            risk = alert.get('riskcode', '0')
            risk_desc = alert.get('riskdesc', 'Unknown')
            alerts_by_risk[risk_desc] += 1
            total_alerts += 1

    # Determine overall risk level
    risk_mapping = {
        '3': 'Critical',
        '2': 'High',
        '1': 'Medium',
        '0': 'Low'
    }

    overall_risk = 'Low'
    if alerts_by_risk.get('High', 0) > 0:
        overall_risk = 'High'
    if alerts_by_risk.get('Critical', 0) > 0:
        overall_risk = 'Critical'

    # Build summary
    summary = []
    summary.append("=" * 80)
    summary.append("ZAP PASSIVE SECURITY SCAN - EXECUTIVE SUMMARY")
    summary.append("=" * 80)
    summary.append("")

    # Report Details
    summary.append("REPORT DETAILS")
    summary.append("-" * 80)
    summary.append(f"Report Type: Passive Security Scan")
    summary.append(f"Scanner: {report_name} (Version {report_version})")
    summary.append(f"Generated: {report_generated}")
    summary.append(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    summary.append("")

    # Security Findings
    summary.append("SECURITY FINDINGS SUMMARY")
    summary.append("-" * 80)
    summary.append(f"Total Vulnerabilities Identified: {total_alerts}")
    summary.append("")
    summary.append("Vulnerability Distribution by Severity:")

    critical_count = alerts_by_risk.get('Critical', 0)
    high_count = alerts_by_risk.get('High', 0)
    medium_count = alerts_by_risk.get('Medium', 0)
    low_count = alerts_by_risk.get('Low', 0)
    info_count = alerts_by_risk.get('Informational', 0)

    summary.append(f"  • Critical:      {critical_count:>3} issues")
    summary.append(f"  • High:          {high_count:>3} issues")
    summary.append(f"  • Medium:        {medium_count:>3} issues")
    summary.append(f"  • Low:           {low_count:>3} issues")
    summary.append(f"  • Informational: {info_count:>3} issues")
    summary.append("")

    # Risk Assessment
    summary.append("RISK ASSESSMENT")
    summary.append("-" * 80)

    if critical_count > 0:
        risk_emoji = "🔴"
        risk_level = "CRITICAL"
    elif high_count > 0:
        risk_emoji = "🟠"
        risk_level = "HIGH"
    else:
        risk_emoji = "🟡"
        risk_level = "MODERATE"

    summary.append(f"Overall Risk Level: {risk_emoji} {risk_level}")
    summary.append("")

    if critical_count > 0:
        summary.append("⚠️  IMMEDIATE ACTION REQUIRED:")
        summary.append(f"  - {critical_count} critical-severity vulnerabilities require immediate remediation")
        summary.append("  - These issues pose significant security risks to the application")
        summary.append("")

    if high_count > 0:
        summary.append("HIGH PRIORITY:")
        summary.append(f"  - {high_count} high-severity issues should be addressed urgently")
        summary.append("")

    # Insights
    summary.append("SYSTEM INSIGHTS")
    summary.append("-" * 80)
    summary.append(f"Total Insights Detected: {len(insights)}")

    for level in ['Critical', 'High', 'Medium', 'Low']:
        count = len(insights_by_level.get(level, []))
        if count > 0:
            summary.append(f"  • {level} Insights: {count}")
    summary.append("")

    # Scope
    summary.append("SCAN SCOPE")
    summary.append("-" * 80)
    summary.append(f"Number of Sites/Endpoints Scanned: {len(sites)}")

    if sites:
        summary.append("Sites/Endpoints Analyzed:")
        for site in sites[:5]:
            site_name = site.get('@name', 'Unknown')
            site_alerts = len(site.get('alerts', []))
            summary.append(f"  • {site_name} ({site_alerts} alerts)")

        if len(sites) > 5:
            summary.append(f"  • ... and {len(sites) - 5} more")

    summary.append("")

    # Recommendations
    summary.append("RECOMMENDATIONS")
    summary.append("-" * 80)
    summary.append("1. IMMEDIATE (Within 24-48 hours):")
    summary.append("   • Review and address all critical and high-severity findings")
    summary.append("   • Assign responsible teams for remediation")
    summary.append("")
    summary.append("2. SHORT-TERM (Within 1-2 weeks):")
    summary.append("   • Implement fixes for critical vulnerabilities")
    summary.append("   • Begin remediation of high-severity issues")
    summary.append("   • Document remediation progress")
    summary.append("")
    summary.append("3. MEDIUM-TERM (Within 1 month):")
    summary.append("   • Complete remediation of all identified vulnerabilities")
    summary.append("   • Conduct follow-up security scan to verify fixes")
    summary.append("   • Implement preventive security measures")
    summary.append("")

    # Next Steps
    summary.append("NEXT STEPS")
    summary.append("-" * 80)
    summary.append("1. Review this summary with security and development teams")
    summary.append("2. Prioritize vulnerability remediation based on risk severity")
    summary.append("3. Assign ownership and establish remediation timelines")
    summary.append("4. Conduct follow-up security scan after remediation efforts")
    summary.append("5. Implement continuous security scanning in the development pipeline")
    summary.append("")

    summary.append("=" * 80)
    summary.append(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    summary.append("=" * 80)

    # Save to file
    summary_text = "\n".join(summary)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(summary_text)

    print(f"✓ Executive summary saved to: {output_file}")
    print("\n" + summary_text)

if __name__ == "__main__":
    generate_json_executive_summary()

