import streamlit as st
import pandas as pd

st.set_page_config(page_title="DataOps Cost Analyzer", layout="wide")

st.title("💼 DataOps Cost Analyzer")
st.markdown("Understand and manage your DataOps costs across infrastructure, tooling, labor, and governance.")

# Sidebar Inputs
st.sidebar.header("🔧 Input Parameters")
data_volume = st.sidebar.slider("Data Volume (GB/month)", 10, 10000, 500)
pipeline_count = st.sidebar.slider("Number of Pipelines", 1, 100, 10)
team_size = st.sidebar.slider("Engineering Team Size", 1, 20, 5)
tooling_cost = st.sidebar.number_input("Monthly Tooling Cost ($)", 0, 10000, 2000)
cloud_tier = st.sidebar.selectbox("Cloud Tier", ["Standard", "Premium", "Enterprise"])

# Cost Estimation Logic
infra_multiplier = {"Standard": 1.0, "Premium": 1.5, "Enterprise": 2.0}
infra_cost = data_volume * 0.10 * infra_multiplier[cloud_tier]
labor_cost = team_size * 10000
governance_cost = pipeline_count * 50
observability_cost = pipeline_count * 30
total_cost = infra_cost + tooling_cost + labor_cost + governance_cost + observability_cost

# Display Results
st.subheader("📊 Estimated Monthly Costs")
cost_df = pd.DataFrame({
    "Category": ["Infrastructure", "Tooling & Licenses", "Engineering Labor", "Governance", "Observability"],
    "Estimated Cost ($)": [infra_cost, tooling_cost, labor_cost, governance_cost, observability_cost]
})
st.dataframe(cost_df, use_container_width=True)

st.metric(label="💰 Total Estimated Monthly Cost", value=f"${total_cost:,.2f}")

# Recommendations
st.subheader("🧠 Optimization Tips")
st.markdown("""
- **Archive infrequent data** to cold storage tiers to reduce infra costs.
- **Audit pipeline schedules** to eliminate redundant jobs.
- **Use open-source tools** where feasible to reduce licensing fees.
- **Prioritize observability** for critical assets only.
- **Tag resources** for better cost attribution and tracking.
""")

# Footer
st.caption("Built by a data & analytics consultant for scalable, cost-conscious DataOps.")
