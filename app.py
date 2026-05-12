import streamlit as st

st.title("BMI Calculator")

name = st.text_input("Enter your name")

weight = st.number_input("Enter your weight (kg)", min_value=1.0)

height = st.number_input("Enter your height (m)", min_value=0.1)

if st.button("Calculate BMI"):

    bmi = weight / (height ** 2)

    st.write(f"Hello {name}")
    st.write(f"Your BMI is: {bmi:.2f}")

    if bmi < 18.5:
        st.success("You are Underweight")

    elif bmi < 25:
        st.success("You are Normal Weight")

    elif bmi < 30:
        st.warning("You are Overweight")

    else:
        st.error("You are Obese")