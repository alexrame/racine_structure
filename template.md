<link rel="stylesheet" href="style.css">

<div class="header">
  <div>
    <h1 style="color: #2c3e50; margin:0;font-weight: bold;">COMMERCIAL QUOTE</h1>
    <p><strong>Quote No:</strong> {{ devis_no }}<br>
    <strong>Date:</strong> {{ date }}<br>
    <strong>Valide jusqu'au:</strong> {{ valid_until }}</p>
  </div>
  <div class="company-details">
    <h2 style="margin:0;">Racine Structure</h2>
    <p>49 rue de Buzenval<br>75020 Paris, France</p>
  </div>
</div>

<hr>

<div class="billing-details">
  <h3 style="margin-bottom: 5px;">Quote For:</h3>
  <strong>{{ client.name }}</strong><br>
  {{ client.address }}<br>
  {{ client.email }}
</div>

<table>
  <tr>
    <th>Description</th>
    <th class="center">Qty</th>
    <th class="right">Unit Price (€)</th>
    <th class="right">Total (€)</th>
  </tr>{% for item in items %}
  <tr>
    <td><strong>{{ item.desc }}</strong><br><em>{{ item.detail }}</em></td>
    <td class="center">{{ item.qty }}</td>
    <td class="right">{{ "%.2f"|format(item.price) }}</td>
    <td class="right">{{ "%.2f"|format(item.total) }}</td>
  </tr>{% endfor %}
</table>

<div class="totals">
  <p>Sous-total (HT):€ {{ "%.2f"|format(subtotal) }}</p>
  <p>Sous-total après remise (HT):€ {{ "%.2f"|format(subtotal_after_remise) }}</p>
  <p>TVA:€ {{ "%.2f"|format(tva) }}</p>
  <h3 style="color: #2c3e50; margin-top: 5px;font-weight: bold;">Total (TTC):€ {{ "%.2f"|format(grand_total) }}</h3>
</div>
<hr>

### Terms & Conditions
1. **Payment Terms:** 30% deposit upon acceptance of this quote, 70% upon completion.
2. **Timeline:** Work will commence within 7 business days of deposit receipt.
3. **Validity:** This proposal is valid for 30 days from the date of issue.

**Accepted By (Signature & Date):**