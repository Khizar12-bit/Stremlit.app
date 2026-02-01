import pandas as pd
import numpy as np
import streamlit as st

import streamlit as st

st.set_page_config(page_title="Streamlit Portal", layout="centered")

st.title("🚀 Streamlit Portal")
st.subheader("Assignment Project with 6 Components")

# 1. Text Input
name = st.text_input("Enter your name")

# 2. Number Input
age = st.number_input("Enter your age", min_value=1, max_value=100)

# 3. Select Box
course = st.selectbox(
    "Select your course",
    ["Python", "Data Science", "AI", "Web Development"]
)

# 4. Slider
rating = st.slider("Rate your interest in Streamlit", 1, 10)

# 5. Checkbox
agree = st.checkbox("I agree to the terms and conditions")

# 6. Button
if st.button("Submit"):
    if agree:
        st.success("Form Submitted Successfully ✅")
        st.write("### Submitted Data")
        st.write(f"**Name:** {name}")
        st.write(f"**Age:** {age}")
        st.write(f"**Course:** {course}")
        st.write(f"**Interest Rating:** {rating}/10")
    else:
        st.error("Please agree to the terms and conditions ❌")
