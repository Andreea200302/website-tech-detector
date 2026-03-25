import json

with open("output.json") as f:
    results = json.load(f)

total_technologies = 0
tech_count = {}

for site in results:
    techs = site.get("technologies", {})
    for category, value in techs.items():
        if isinstance(value, list):
            for t in value:
                name = t["name"]
                tech_count[name] = tech_count.get(name, 0) + 1
                total_technologies += 1
        else:
            name = value["name"]
            tech_count[name] = tech_count.get(name, 0) + 1
            total_technologies += 1

print(f"Total tehnologii detectate: {total_technologies}")
print(f"\n Top tehnologii găsite:")
for tech, count in sorted(tech_count.items(), key=lambda x: -x[1]):
    print(f"  {tech}: {count} site-uri")