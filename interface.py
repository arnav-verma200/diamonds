import joblib
import numpy as np
import requests
from dotenv import load_dotenv
import os

model = joblib.load("diamond_price_model.pkl")

cut_map = {
    "fair": 0,
    "good": 1,
    "very good": 2,
    "premium": 3,
    "ideal": 4
}

color_map = {
    "j": 0,
    "i": 1,
    "h": 2,
    "g": 3,
    "f": 4,
    "e": 5,
    "d": 6
}

clarity_map = {
    "i1": 0,
    "si2": 1,
    "si1": 2,
    "vs2": 3,
    "vs1": 4,
    "vvs2": 5,
    "vvs1": 6,
    "if": 7
}

carat = float(input("Carat: "))

cut_inp = input("Cut (Fair/Good/Very Good/Premium/Ideal): ").strip().lower()
while cut_inp not in cut_map:
    cut_inp = input("Cut (Fair/Good/Very Good/Premium/Ideal): ").strip().lower()
cut_en = cut_map[cut_inp]


color_inp = input("Color (D–J): ").strip().lower()
while color_inp not in color_map:
    color_inp = input("Color (D–J): ").strip().lower()
color_en = color_map[color_inp]


clarity_inp = input("Clarity (IF, VVS1, VVS2, VS1, VS2, SI1, SI2, I1): ").strip().lower()
while clarity_inp not in clarity_map:
    clarity_inp = input("Clarity (IF, VVS1, VVS2, VS1, VS2, SI1, SI2, I1): ").strip().lower()
clarity_en = clarity_map[clarity_inp]


depth = float(input("Depth: "))
table = float(input("Table: "))
x = float(input("X dimension: "))
y = float(input("Y dimension: "))
z = float(input("Z dimension: "))

features = np.array([[carat, cut_en, color_en, clarity_en, depth, table, x, y, z]])
price = model.predict(features)[0]

#_________________________________________________________________________________________
load_dotenv()
api = os.getenv("api_key")
url = f"https://v6.exchangerate-api.com/v6/{api}/latest/USD"

res = requests.get(url)
data = res.json()

inr = data["conversion_rates"]["INR"]
#__________________________________________________________________________________________

print(f"\nPredicted Price: ${price:.2f}\n")
print(f"\nPredicted Price INR : {price*inr:.2f}\n")
