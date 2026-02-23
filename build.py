"""
python3 build.py data_arame.yaml
>> data_arame.md
then markdown2pdf
>> data_arame.pdf

Prerequesites: some python package
python3 -m venv .venv
source .venv/bin/activate
pip install pyyaml jinja2
"""

import sys
import yaml
from pathlib import Path
from jinja2 import Template
from datetime import datetime, timedelta

# 1. Handle Command Line Arguments
if len(sys.argv) < 2:
    print("❌ Error: You must provide a YAML file as an argument.")
    print("👉 Usage: python build.py <path/to/data.yaml>")
    sys.exit(1)

# Get the YAML file path from the argument
yaml_file_path = Path(sys.argv[1])

# 2. Load the data
with open(yaml_file_path, 'r') as file:
    data = yaml.safe_load(file)

# Generate the Markdown file path (same path, but with .md extension)
md_file_path = yaml_file_path.with_suffix('.md')

# 3. Fonction pour formater la date proprement en français
mois_francais = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre"
]
def formater_date_fr(date_obj):
    # Si c'est le 1er jour du mois, on écrit "1er", sinon on met juste le chiffre
    jour = "1er" if date_obj.day == 1 else str(date_obj.day)
    mois = mois_francais[date_obj.month - 1]
    annee = date_obj.year
    return f"{jour} {mois} {annee}"

today = datetime.now()
valid_date = today + timedelta(days=30)

data['date'] = formater_date_fr(today)
data['valid_until']  = formater_date_fr(valid_date)

for item in data['items']:
    item['total'] = item['qty'] * item['price']
data['subtotal'] = sum([item['total'] for item in data['items']])
data['subtotal_after_remise'] = data['subtotal'] * (1 - data['remise_proportion'])
data['tva'] = data['tva_proportion'] * data['subtotal_after_remise']
data['grand_total'] = data['subtotal_after_remise'] + data['tva']

# 4. Load the fixed template 
# (Assuming template.md is in the same folder you are running the script from)
template_path = Path('template.md')
if not template_path.is_file():
    print("❌ Error: 'template.md' not found in the current directory.")
    sys.exit(1)

with open(template_path, 'r', encoding='utf-8') as file:
    template = Template(file.read())

# 5. Render and save the final Markdown
rendered_md = template.render(data)

with open(md_file_path, 'w', encoding='utf-8') as file:
    file.write(rendered_md)

print(f"✅ Success! Generated: {md_file_path}")