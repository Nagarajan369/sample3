import pandas as pd
import pdfkit

# Path to wkhtmltopdf
path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

# Read CSV
df = pd.read_csv("products.csv")

# Create empty HTML string
product_html = ""

# LOOP THROUGH PRODUCTS
for index, row in df.iterrows():

    product_html += f"""
<div class="catalog-page">

<div class="product-title">
{row['Name']}
</div>

<table class="product-table">

<tr>

<td class="image-cell">
<img src="{row['ImageURL']}">
</td>

<td class="details-cell-1">

<div class="description-title">
Description
</div>

<ul class="description">
<li>{row['Description']}</li>
</ul>

</td>

<td class="details-cell-2">
      <div class="special-title">
Special Price
</div>

<div class="price-badge">
₹ {row['Special Price']} + GST
</div>

<div class="mrp">
MRP : {row['MRP']}
</div>

</td>

</tr>

</table>

</div>
    """

# Read template
with open("template.html", "r", encoding="utf-8") as f:
    html = f.read()

# Insert products into template
html = html.replace("{{products}}", product_html)

# Save HTML file
with open("catalog.html", "w", encoding="utf-8") as f:
    f.write(html)

# PDF options
options = {"page-width": "1920px", "page-height": "1080px", "encoding": "UTF-8"}

# Convert HTML to PDF
pdfkit.from_file("catalog.html", "catalog.pdf", configuration=config, options=options)

print("Catalog Generated Successfully!")
