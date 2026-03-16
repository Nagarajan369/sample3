from flask import Flask, render_template, request, send_file
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)


@app.route("/")
def home():
    data = pd.read_csv("products.csv")
    brands = sorted(data["Brand"].unique())
    return render_template("index.html", brands=brands)


@app.route("/preview", methods=["POST"])
def preview():

    data = pd.read_csv("products.csv")

    selected_brands = request.form.getlist("brand")
    min_price = request.form.get("min_price")
    max_price = request.form.get("max_price")
    product_search = request.form.get("product_search")

    filtered = data

    if selected_brands:
        filtered = filtered[filtered["Brand"].isin(selected_brands)]

    if min_price:
        filtered = filtered[filtered["Price"] >= float(min_price)]

    if max_price:
        filtered = filtered[filtered["Price"] <= float(max_price)]

    if product_search:
        filtered = filtered[
            filtered["Product Name"].str.contains(product_search, case=False, na=False)
        ]

    products = filtered.to_dict(orient="records")

    return render_template("preview.html", products=products)


@app.route("/generate", methods=["POST"])
def generate():

    data = pd.read_csv("products.csv")

    selected_brands = request.form.getlist("brand")
    min_price = request.form.get("min_price")
    max_price = request.form.get("max_price")
    product_search = request.form.get("product_search")

    filtered = data

    if selected_brands:
        filtered = filtered[filtered["Brand"].isin(selected_brands)]

    if min_price:
        filtered = filtered[filtered["Price"] >= float(min_price)]

    if max_price:
        filtered = filtered[filtered["Price"] <= float(max_price)]

    if product_search:
        filtered = filtered[
            filtered["Product Name"].str.contains(product_search, case=False, na=False)
        ]

    styles = getSampleStyleSheet()

    pdf_file = "catalogue.pdf"

    content = []

    # If no products found
    if filtered.empty:
        content.append(Paragraph("No products found", styles["Normal"]))
    else:
        for index, row in filtered.iterrows():
            text = f"{row['Brand']} - {row['Product Name']} - ₹{row['Price']}"
            content.append(Paragraph(text, styles["Normal"]))

    pdf = SimpleDocTemplate(pdf_file)
    pdf.build(content)

    return send_file(pdf_file, as_attachment=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
