import streamlit as st


def main():
    st.title("大模型学习情况调查问卷")

    # 问题 1
    city = st.text_input("Q1：您现在在哪个城市，是否在职，所从事的工作是什么？")

    # 问题 2
    cognition = st.text_area("Q2：对大模型有多少认知，了解多少原理与技术点？")

    # 问题 3
    core_demand = st.text_input("Q3：学习大模型的最核心需求是什么？")

    # 问题 4
    programming_base = st.text_input("Q4：是否有 Python 编程基础或者其他编程基础，有没有写过代码？")

    # 问题 5
    study_time = st.text_input("Q5：每天能花多少时间用于学习，大致空闲时间点处于什么时段?")

    # 问题 6
    additional_question = st.text_area("Q6：除以上五点外是否还有其他问题想要补充。如有请按照如下格式进行补充")

    # 生成按钮
    if st.button("生成"):
        result = f"Q1: {city}\nQ2: {cognition}\nQ3: {core_demand}\nQ4: {programming_base}\nQ5: {study_time}\nQ6: {additional_question}"
        # 这里模拟将内容发送给大模型，实际使用时需要替换为真实的调用大模型的代码
        print("将以下内容发送给大模型：")
        print(result)
        st.success("内容已模拟发送给大模型！")


if __name__ == "__main__":
    main()
    