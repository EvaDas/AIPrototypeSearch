import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# Title
st.title("Product Search App")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("EvaAppCSV01.csv", encoding="latin1")
    # return pd.read_csv("/Users/evadas/Library/CloudStorage/OneDrive-Personal/McBook/Companies_ED/EvaAppCSV01.csv", skiprows=1, encoding="latin1")
   # df = pd.read_csv("/Users/evadas/Documents/OneDrive_8Sep25/McBook/Companies_ED/EvaAppCSV.csv", encoding="latin1")

df = load_data()
df.columns = df.columns.str.strip().str.lower()
#st.write(df.columns)
st.write("Columns:", df.columns.tolist())

# -----------------------------
# SIDEBAR FILTERS (REFINERS)
# -----------------------------
st.sidebar.header("🔎 Filters")

# Category filter
categories = st.sidebar.multiselect(
    "Category",
    options=df["category"].unique(),
    default=df["category"].unique()
)

# Price filter
min_price, max_price = st.sidebar.slider(
    "Price Range",
    int(df["price"].min()),
    int(df["price"].max()),
    (int(df["price"].min()), int(df["price"].max()))
)

# Rating filter
min_rating = st.sidebar.slider(
    "Minimum Rating",
    0.0, 5.0, 0.0, 0.1
)

# -----------------------------
# SEARCH + SORT (TOP BAR)
# -----------------------------
col1, col2 = st.columns([3, 1])

with col1:
    search = st.text_input("🔍 Search products")

with col2:
    sort_option = st.selectbox(
        "Sort by",
        ["Relevance", "Price: Low to High", "Price: High to Low", "Rating"]
    )

# -----------------------------
# FILTER LOGIC
# -----------------------------
filtered_df = df.copy()

# Apply search across multiple columns
if search:
    search_lower = search.lower()
    filtered_df = filtered_df[
        filtered_df.apply(
            lambda row: search_lower in row["name"].lower()
            or search_lower in row["description"].lower()
            or search_lower in row["category"].lower(),
            axis=1
        )
    ]

# Apply refiners
filtered_df = filtered_df[
    (filtered_df["category"].isin(categories)) &
    (filtered_df["price"].between(min_price, max_price)) &
    (filtered_df["rating"] >= min_rating)
]

# -----------------------------
# SORTING
# -----------------------------
if sort_option == "Price: Low to High":
    filtered_df = filtered_df.sort_values(by="price", ascending=True)
elif sort_option == "Price: High to Low":
    filtered_df = filtered_df.sort_values(by="price", ascending=False)
elif sort_option == "Rating":
    filtered_df = filtered_df.sort_values(by="rating", ascending=False)

# -----------------------------
# DISPLAY RESULTS
# -----------------------------
st.write(f"### Showing {len(filtered_df)} result(s)")

for _, row in filtered_df.iterrows():
    st.markdown(f"""
    **{row['name']}**  
    Category: {row['category']}  
    💲 Price: ${row['price']}  
    ⭐ Rating: {row['rating']}  
    📝 {row['description']}
    ---
    """)
