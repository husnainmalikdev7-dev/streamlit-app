import socket
from datetime import datetime

import pandas as pd
import streamlit as st

st.set_page_config(page_title="DevOps Streamlit Demo", page_icon=":rocket:")

st.title("DevOps Streamlit Demo")
st.write("Deployed with Git, Docker, Amazon ECR and Amazon ECS.")

col1, col2 = st.columns(2)
col1.metric("Container hostname", socket.gethostname())
col2.metric("Server time (UTC)", datetime.utcnow().strftime("%H:%M:%S"))

name = st.text_input("Your name")
if name:
    st.success(f"Hello, {name}!")

points = st.slider("Number of data points", 5, 50, 20)
data = pd.DataFrame({"x": range(points), "square": [i**2 for i in range(points)]})
st.line_chart(data, x="x", y="square")
