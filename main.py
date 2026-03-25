import json
from scraper import fetch_site
from detectors import detect_technologies

def analyze_domain(domain):
    print(f"Analyzing: {domain}")
    data = fetch_site(domain)

    if "error" in data:
        return {"domain": domain, "error": data["error"], "technologies": {}}

    custom = detect_technologies(data)

    return {
        "domain": domain,
        "technologies": custom
    }

def main():
    with open("domains.txt") as f:
        domains = [line.strip() for line in f if line.strip()]

    results = []
    for domain in domains:
        result = analyze_domain(domain)
        results.append(result)

    with open("output.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
