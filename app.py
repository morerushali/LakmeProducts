import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load Excel
data = pd.read_excel("C:/Users/rushu/OneDrive/Desktop/PRICE RECOMMENDATION SYSTEM PART 2/LakmePriceOptima/Lakmepart2.xlsx")
data.columns = data.columns.str.strip()

products = data.to_dict(orient="records")

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/predict", methods=["POST"])
def predict():
    product_id = int(request.form["product_id"])

    selected = data[data["ProductID"] == product_id].iloc[0]

    mrp = selected["MRP"]
    discount = selected["Discount"]
    gst = selected["GST"]

    discount_amount = mrp * (discount / 100)
    final_price = (mrp - discount_amount)
    final_price = final_price + (final_price * gst / 100)

    return render_template("result.html",
                           product=selected["ProductName"],
                           mrp=mrp,
                           discount=discount,
                           gst=gst,
                           price=round(final_price, 2))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)