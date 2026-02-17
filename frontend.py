import streamlit as st
import requests

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="AI SQL Optimizer",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------
st.markdown("""
<style>
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 8px;
    height: 45px;
}
.query-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #f5f5f5;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------
st.title("🚀 AI SQL Query Optimizer")
st.markdown("Optimize your SQL queries intelligently")

# ---------------------------------------------------
# SIDEBAR - API CONFIG
# ---------------------------------------------------
st.sidebar.header("⚙ API Settings")

api_url = st.sidebar.text_input(
    "Optimizer API URL",
    value="http://127.0.0.1:8000/optimizer/"
)

# ---------------------------------------------------
# REQUIRED FIELD 1 - SQL FILE
# ---------------------------------------------------
st.subheader("📂 Upload SQL File (Required)")

uploaded_file = st.file_uploader(
    "Upload .sql file",
    type=["sql"]
)

# Save file temporarily
sql_file_path = None
if uploaded_file:
    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())
    sql_file_path = uploaded_file.name
    st.success("File uploaded successfully ✅")

# ---------------------------------------------------
# REQUIRED FIELD 2 - ADD QUERIES ONE BY ONE
# ---------------------------------------------------
st.subheader("📝 Add SQL Queries (Required)")

# Initialize session state for dynamic queries
if "queries" not in st.session_state:
    st.session_state.queries = [""]

def add_query():
    st.session_state.queries.append("")

def remove_query(index):
    st.session_state.queries.pop(index)

# Display Query Inputs
for i in range(len(st.session_state.queries)):
    col1, col2 = st.columns([9, 1])

    with col1:
        st.session_state.queries[i] = st.text_area(
            f"Query {i+1}",
            value=st.session_state.queries[i],
            key=f"query_{i}",
            height=120
        )

    with col2:
        if len(st.session_state.queries) > 1:
            if st.button("❌", key=f"remove_{i}"):
                remove_query(i)
                st.rerun()

# Add Query Button
st.button("➕ Add Another Query", on_click=add_query)

# ---------------------------------------------------
# OPTIMIZE BUTTON
# ---------------------------------------------------
st.markdown("---")

if st.button("🔍 Optimize Queries", use_container_width=True):

    # VALIDATION
    if not uploaded_file:
        st.error("SQL file is required ❌")
        st.stop()

    valid_queries = [
        q.strip() + ";" 
        for q in st.session_state.queries 
        if q.strip()
    ]

    if not valid_queries:
        st.error("At least one query is required ❌")
        st.stop()

    payload = {
        "sql_file_path": sql_file_path,
        "raw_query": valid_queries
    }

    try:
        with st.spinner("Optimizing queries... ⏳"):
            response = requests.post(
                api_url,
                headers={
                    "accept": "application/json",
                    "Content-Type": "application/json"
                },
                json=payload
            )

        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])

            st.success("Optimization Completed ✅")

            # ---------------------------------------------------
            # DISPLAY RESULTS
            # ---------------------------------------------------
            for i, result in enumerate(results, start=1):
                with st.expander(f"📊 Query {i} Result", expanded=True):

                    st.markdown("### 📌 Original Query")
                    st.code(result.get("original_query", ""), language="sql")

                    st.markdown("### ⚡ Optimized Query")
                    optimized = result.get("optimized_query", "")

                    if "ERROR" in optimized:
                        st.error(optimized)
                    else:
                        st.code(optimized, language="sql")

                    st.markdown("### 🧠 Explanation")
                    st.info(result.get("explanation", ""))

                    st.markdown("### 📈 Index Suggestions")
                    indexes = result.get("index_suggestions", [])

                    if indexes and indexes != ["N/A"]:
                        for idx in indexes:
                            st.code(idx, language="sql")
                    else:
                        st.write("No index suggestions available.")

        else:
            st.error(f"API Error: {response.status_code}")
            st.text(response.text)

    except Exception as e:
        st.error(f"Connection Error: {str(e)}")
