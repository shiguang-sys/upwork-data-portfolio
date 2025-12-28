import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --- 1. Page Configuration (Wide Layout for Dashboard feel) ---
st.set_page_config(
    page_title="Data Cleaning Automation Portfolio",
    page_icon="🧹",
    layout="wide"
)

# --- 2. Load Data Function ---
@st.cache_data
def load_data():
    # Load Cleaned Data
    clean_path = Path(__file__).parent / "cleaned_product_data.csv"
    df_clean = pd.read_csv(clean_path)
    
    # Load Raw Data (For comparison showcase)
    raw_path = Path(__file__).parent / "raw_product_data.csv"
    df_raw = pd.read_csv(raw_path)
    
    return df_clean, df_raw

try:
    df, df_raw = load_data()
except FileNotFoundError:
    st.error("❌ Data files not found. Please ensure CSV files are in the same directory.")
    st.stop()

# --- 3. Sidebar: Profile & Filters ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
    st.title("Freelance Data Pro")
    st.markdown("**Automated Data Cleaning & Visualization**")
    
    st.divider()
    
    # Filter Section
    st.header("🔍 Filters")
    # Get unique categories for filter
    categories = df['category'].unique()
    selected_category = st.multiselect(
        "Select Category:",
        options=categories,
        default=categories
    )
    
    # Filter logic
    if not selected_category:
        filtered_df = df
    else:
        filtered_df = df[df['category'].isin(selected_category)]

    st.info(
        """
        **Hire Me on Upwork:**
        Need custom Python scripts or data cleaning?
        [👉 Check my Profile](#) 
        *(https://www.upwork.com/freelancers/~01d550eb74606d8546)*
        """
    )

# --- 4. Main Content Area ---

st.title("📊 E-commerce Inventory Intelligence")
st.markdown("An automated dashboard built with **Python**, **Pandas**, and **Streamlit**.")

# Metric Cards (KPIs)
total_value = (filtered_df['price'] * filtered_df['stock_count']).sum()
total_stock = filtered_df['stock_count'].sum()
avg_price = filtered_df['price'].mean()
sku_count = filtered_df['product_id'].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Inventory Value", f"${total_value:,.2f}")
col2.metric("📦 Total Stock Units", f"{total_stock:,}")
col3.metric("🏷️ Avg. Unit Price", f"${avg_price:,.2f}")
col4.metric("🔢 Active SKUs", sku_count)

st.divider()

# --- 5. Tabs for Different Views ---
tab1, tab2, tab3 = st.tabs(["📈 Dashboard Analysis", "🧹 Data Cleaning Showcase", "💾 Source Data"])

# Tab 1: Visualizations (The Result)
with tab1:
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Inventory by Category")
        # Using Plotly for interactive charts
        fig_bar = px.bar(
            filtered_df.groupby('category')['stock_count'].sum().reset_index(),
            x='category', 
            y='stock_count',
            color='category',
            template="plotly_white",
            title="Stock Distribution"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_chart2:
        st.subheader("Price Distribution")
        fig_box = px.box(
            filtered_df, 
            x='category', 
            y='price',
            color='category',
            template="plotly_white",
            title="Price Ranges per Category"
        )
        st.plotly_chart(fig_box, use_container_width=True)

# Tab 2: The "Before vs After" (The Upwork Selling Point)
with tab2:
    st.markdown("### Why you need a Data Cleaning Specialist")
    st.markdown("Below is a comparison between the raw, messy data input and the automated cleaned output.")
    
    col_raw, col_clean = st.columns(2)
    
    with col_raw:
        st.error("❌ Before: Raw Data")
        st.caption("Issues: Null values, inconsistent capitalization, currency symbols mixed with numbers.")
        st.dataframe(df_raw.head(10), use_container_width=True)
        
    with col_clean:
        st.success("✅ After: Cleaned Data")
        st.caption("Fixes: Standardized categories, converted types, removed duplicates, handled missing values.")
        st.dataframe(df.head(10), use_container_width=True)
        
    st.markdown("---")
    st.subheader("🛠️ The Code Behind This")
    st.markdown("This dashboard is powered by a robust Python cleaning script. Here is a snippet of the automation logic:")
    
    # Displaying your actual cleaning code logic simply
    code_snippet = '''
    # Sample Logic from portfolio.py
    
    def clean_data(df):
        # 1. Standardize Categories
        df['category'] = df['category'].str.lower().str.strip()
        
        # 2. Fix Price Column (Remove '$', convert to float)
        df['price'] = df['price'].astype(str).str.replace('$', '').astype(float)
        
        # 3. Handle Missing Values
        df['stock_count'] = df['stock_count'].fillna(0).astype(int)
        
        return df
    '''
    st.code(code_snippet, language='python')

# Tab 3: Data Download
with tab3:
    st.markdown("### Export Data")
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Cleaned CSV",
        data=csv,
        file_name='cleaned_inventory_data.csv',
        mime='text/csv',
    )
    st.dataframe(filtered_df, use_container_width=True)