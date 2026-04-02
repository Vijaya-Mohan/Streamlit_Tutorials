import streamlit as st
import pandas as pd
data = {"Product": ["Television", "Car", "Shirt", "Bag", "Helmet", "Phone", "Laptop", "Watch", "Shoes", "Headphones", "Bike", "Saree", "Bicycle", "Earings",],
        "Sales": [100, 150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750], 
        "Category": ["Electronics", "Automotive", "Apparel", "Accessories", "Sports", "Electronics", "Electronics", "Electronics", "Apparel", "Electronics", "Automotive", "Apparel", "Sports", "Accessories"]}
df = pd.DataFrame(data)
st.title("Sales data")
st.subheader("Sales data for MasAI Enterprise")

with st.sidebar:
    selected = st.selectbox("Select a category", df["Category"].unique())
    filtered_df = df[df["Category"] == selected]

st.dataframe(filtered_df, use_container_width=True)
st.line_chart(filtered_df["Sales"])
