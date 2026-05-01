import streamlit as st


st.set_page_config(page_title="Simple Calculator", page_icon="🧮")
st.title("🧮 Simple Calculator")

num1 = st.number_input("첫 번째 숫자", value=0.0)
num2 = st.number_input("두 번째 숫자", value=0.0)
operation = st.selectbox("연산 선택", ["+", "-", "×", "÷"])

if st.button("계산하기"):
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "×":
        result = num1 * num2
    else:
        if num2 == 0:
            st.error("0으로 나눌 수 없습니다.")
            st.stop()
        result = num1 / num2

    st.success(f"결과: {result}")
