# main.py
import os

SCRIPT_TEXT = '''Company: Apex Copywriting sells digital marketing content and SEO articles.
Job: Freelance Blog Post Writer.
Work: Write a draft about local coffee shops.
- Local cafes brew community spirit daily.
- Customers enjoy artisanal beans and quiet corners.
- Baristas craft each espresso with immense care.
Shift lead: 62/100. Lacks SEO keyword density for local search.
Work, again: Write a draft about local coffee shops using SEO keywords.
- Local coffee shops brew community spirit daily.
- Customers enjoy artisanal coffee beans and quiet corners.
- Baristas craft each espresso with immense care.
Shift lead: 88/100. Excellent integration of targeted local search terms now hired.'''

if not (1 <= len(SCRIPT_TEXT) <= 1000):
    raise ValueError("Text length out of bounds")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(SCRIPT_TEXT + "\n")

try:
    if out_dir != "/output":
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SCRIPT_TEXT + "\n")
except Exception:
    pass

print(f"Successfully wrote output to {out_path}")
print(len(SCRIPT_TEXT))
