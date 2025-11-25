import streamlit as st

# 1. Set up the page configuration
st.set_page_config(page_title="Streamlit Calculator", page_icon="🧮")

# 2. Add a title and description
st.title("🧮 Simple Web Calculator")
st.write("This is a pure Python web app created using Streamlit.")

# 3. Create the input sections
# We use 'columns' to make it look side-by-side
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter the first number", value=0.0, step=1.0)

with col2:
    num2 = st.number_input("Enter the second number", value=0.0, step=1.0)

# 4. Select the operation
operation = st.selectbox(
    "Choose an operation",
    ("Add (+)", "Subtract (-)", "Multiply (*)", "Divide (/)")
)

# 5. Calculate logic
result = 0
calculate_btn = st.button("Calculate Result", type="primary")

if calculate_btn:
    if operation == "Add (+)":
        result = num1 + num2
        st.success(f"The result is: **{result}**")
        
    elif operation == "Subtract (-)":
        result = num1 - num2
        st.success(f"The result is: **{result}**")
        
    elif operation == "Multiply (*)":
        result = num1 * num2
        st.success(f"The result is: **{result}**")
        
    elif operation == "Divide (/)":
        if num2 == 0:
            st.error("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            st.success(f"The result is: **{result}**")

# 6. Sidebar (Optional extras)
st.sidebar.header("About")
st.sidebar.text("Created with Python & Streamlit")
