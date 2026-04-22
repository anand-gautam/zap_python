import json
from datetime import datetime

def analyze_json_report():
    """Analyze ZAP JSON report and generate executive summary."""

    json_file = "zap_passive_scan_report.json"

    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print("Root keys:", list(data.keys()))
    print("\n" + "="*80)

    # Check for OOD structure
    if 'OOD' in data:
        ood = data['OOD']
        print("OOD keys:", list(ood.keys()))

        # Get report metadata
        report_meta = ood.get('report_meta', {})
        print("\nReport Meta:", report_meta)

        # Get sites
        sites = ood.get('site', [])
        print(f"\nNumber of sites: {len(sites)}")
        if sites:
            print("First site keys:", list(sites[0].keys()))
            print("First site content:", json.dumps(sites[0], indent=2)[:500])

    print("\n" + "="*80)

if __name__ == "__main__":
    analyze_json_report()

