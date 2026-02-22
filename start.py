import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression

# Load Excel Data
data = pd.read_excel("C:/Users/rushu/OneDrive/Desktop/PRICE RECOMMENDATION SYSTEM PART 2/LakmePriceOptima/Lakmepart2.xlsx")

# Features (Input)
X = data[["MRP", "Discount", "GST"]]

# Target (Output)
y = data["FinalPrice"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Save Model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved successfully!")