import streamlit as st

st.set_page_config(page_title="配方法一步一步練習", page_icon="🧮", layout="centered")
st.title("配方法一步一步練習（Streamlit 版）")

questions = [
    {
        "title": "第 1 題：x² - 6x - 7 = 0",
        "step1_q": "移常數項後，等號右邊是多少？",
        "step1_ans": "7",
        "step2_q": "兩邊同加「一次項係數一半的平方」，左邊完全平方式括號內是 (x - ___)²？",
        "step2_ans": "3",
        "root_q": "請輸入其中一個解（例如 7 或 -1）：",
        "root_ans": ["7", "-1"],
    },
    {
        "title": "第 2 題：x² + 4x - 1 = 0",
        "step1_q": "移常數項後，等號右邊是多少？",
        "step1_ans": "1",
        "step2_q": "配方後左邊為 (x + ___)²，括號內數字是多少？",
        "step2_ans": "2",
        "root_q": "開根號移項後，x = -2 ± √___，根號內是多少？",
        "root_ans": ["5"],
    },
]

q_idx = st.selectbox("選擇題目", range(len(questions)), format_func=lambda i: questions[i]["title"])
q = questions[q_idx]

st.subheader(q["title"])

a1 = st.text_input(q["step1_q"], key=f"s1_{q_idx}")
if a1:
    if a1.strip() == q["step1_ans"]:
        st.success("第 1 步正確！")
    else:
        st.warning("再檢查一下移項時正負號有沒有變號喔！")

a2 = st.text_input(q["step2_q"], key=f"s2_{q_idx}")
if a2:
    if a2.strip() == q["step2_ans"]:
        st.success("第 2 步正確！")
    else:
        st.warning("提示：一次項係數除以 2 就是括號內的數字。")

a3 = st.text_input(q["root_q"], key=f"s3_{q_idx}")
if a3:
    if a3.strip() in q["root_ans"]:
        st.balloons()
        st.success("答對了！")
    else:
        st.error("尚未完全正確，請再核對一次計算過程。")