from bs4 import BeautifulSoup
import os

REPORT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
REPORT_FILE = os.path.join(REPORT_DIR, "zap_passive_scan_report.json.html")
OUTPUT_FILE = os.path.join(REPORT_DIR, "executive_summary.txt")

def extract_executive_summary():
    try:
        print(f"Reading report from: {REPORT_FILE}")
        with open(REPORT_FILE, 'r', encoding='utf-8') as file:
            soup = BeautifulSoup(file, 'html.parser')

        # Find the executive summary section
        summary_section = soup.find(['h2', 'h1'], string=lambda x: x and 'Executive Summary' in x)

        if summary_section:
            summary_text = [summary_section.get_text(strip=True)]
            summary_text.append("=" * 40)
            summary_text.append("")

            # Get content until the next heading
            for sibling in summary_section.find_next_siblings():
                if sibling.name and sibling.name in ['h1', 'h2', 'h3']:
                    break
                text = sibling.get_text(strip=True)
                if text:
                    summary_text.append(text)

            # Write to file
            with open(OUTPUT_FILE, 'w', encoding='utf-8') as out_file:
                out_file.write("\n".join(summary_text))

            print(f"✓ Executive summary saved to: {OUTPUT_FILE}")
            print(f"\nSummary Preview:")
            print("\n".join(summary_text[:10]))
        else:
            print("❌ Executive Summary section not found in the report")

    except FileNotFoundError:
        print(f"❌ Report file not found: {REPORT_FILE}")
    except Exception as e:
        print(f"❌ Error extracting executive summary: {e}")

if __name__ == "__main__":
    extract_executive_summary()

