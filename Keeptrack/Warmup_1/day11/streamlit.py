import streamlit as st
from factorial import fact

def main():
    st.title("Factorial Calculator")
    number = st.number_input("Enter the number:", min_value=0, max_value=900)
    if st.button("Calculate"):
        result = fact(number)
        st.writer(f"The factorial of {number} is {result}")

if __name__ == "__main__":
    main()