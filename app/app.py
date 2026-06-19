import streamlit as st
import os
from dotenv import load_dotenv

# 1. Load the appropriate .env file based on an environment variable
# If no APP_ENV is set, default to 'dev'
app_env = os.getenv("APP_ENV", "dev")
config_path = f"config/{app_env}.env"

if os.path.exists(config_path):
    load_dotenv(config_path)

# 2. Fetch the environment-specific variables
env_name = os.getenv("ENV_NAME")
project_id = os.getenv("GCP_PROJECT_ID")
bucket_name = os.getenv("STORAGE_BUCKET_NAME")
dataset_name = os.getenv("DATASET_NAME")

# 3. Streamlit UI Elements
st.title("🌩️ Weather & Flight Analytics Platform")
st.sidebar.markdown(f"### 🌐 Environment: **{env_name}**")

st.write(f"This application is dynamically configured to interact with your GCP resources:")
st.json({
    "GCP Project": project_id,
    "Target Cloud Storage Bucket": bucket_name,
    "Target BigQuery Dataset": dataset_name
})

# A sample user interaction that will eventually trigger our Airflow pipeline
st.subheader("Trigger Data Pipeline")
city = st.text_input("Enter a City to analyze flight delays and weather:", "New York")

if st.button("Run Analytics"):
    st.info(f"Simulating: Sending a trigger to Airflow to fetch data for **{city}** in {env_name}...")
    # (Future step: This will make an API call to Cloud Composer/Airflow)