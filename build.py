"""python3 build.py data_cajolie.yaml

>> data_cajolie.md
then markdown2pdf
>> data_cajolie.pdf

Prerequesites: some python package
python3 -m venv .venv
source .venv/bin/activate
pip install pyyaml jinja2
"""

from datetime import datetime, timedelta
from pathlib import Path
import sys
from jinja2 import Template
import yaml

if len(sys.argv) < 2:
  print('❌ Error: You must provide a YAML file as an argument.')
  print('👉 Usage: python build.py <path/to/data.yaml>')
  sys.exit(1)

yaml_file_path = Path(sys.argv[1])

with open(yaml_file_path, 'r') as file:
  data = yaml.safe_load(file)

md_file_path = yaml_file_path.with_suffix('.md')

mois_francais = [
    'janvier',
    'février',
    'mars',
    'avril',
    'mai',
    'juin',
    'juillet',
    'août',
    'septembre',
    'octobre',
    'novembre',
    'décembre',
]


def formater_date_fr(date_obj):
  jour = '1er' if date_obj.day == 1 else str(date_obj.day)
  mois = mois_francais[date_obj.month - 1]
  annee = date_obj.year
  return f'{jour} {mois} {annee}'


def formater_date_short(date_obj):
  return date_obj.strftime('%d/%m/%Y')


today = datetime.now()
valid_date = today + timedelta(days=30)

data['date'] = formater_date_fr(today)
data['date_short'] = formater_date_short(today)
data['valid_until'] = formater_date_fr(valid_date)
data['valid_until_short'] = formater_date_short(valid_date)


def render_list(items, prefix='- '):
  return '\n'.join(f'{prefix}{item}' for item in items)


data['scope_md'] = render_list(data.get('scope', []))
data['elements_connus_md'] = render_list(data.get('elements_connus', []))
data['livrables_md'] = render_list(data.get('livrables', []))

for mission in data.get('missions_option', []):
  mission['details_md'] = render_list(mission.get('details', []))

subtotal = 0
for prestation in data.get('prestations', []):
  prix = prestation.get('prix', 0)
  subtotal += prix
  if isinstance(prix, (int, float)) and prix > 0:
    prestation['prix_display'] = f'{prix:,.2f} €'.replace(',', ' ')
  else:
    prestation['prix_display'] = str(prix)
  prestation['details_md'] = render_list(prestation.get('details', []), '- ')

data['subtotal'] = subtotal

tva_proportion = data.get('tva_proportion', 0.2)
data['tva_pct'] = int(tva_proportion * 100)
data['tva'] = subtotal * tva_proportion
data['grand_total'] = subtotal + data['tva']

data['total_pages'] = data.get('total_pages', 7)

template_path = Path('template.md')
if not template_path.is_file():
  print("❌ Error: 'template.md' not found in the current directory.")
  sys.exit(1)

with open(template_path, 'r', encoding='utf-8') as file:
  template = Template(file.read())

rendered_md = template.render(data)

with open(md_file_path, 'w', encoding='utf-8') as file:
  file.write(rendered_md)

print(f'✅ Success! Generated: {md_file_path}')
