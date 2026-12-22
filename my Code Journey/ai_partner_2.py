import streamlit as st

import os
from openai import OpenAI

st.set_page_config(
    page_title="ai_partner",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

# 大标题
st.title("AI Partner")

# logo
st.logo("resources/logo.png")

# 系统提示词
system_prompt = "你是一个可爱的ai助理"

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示聊天记录
for message in st.session_state.messages:
   st.chat_message(message["role"]).write(message["content"])

# 创建与ai大模型的客户端连接
client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# 消息输入框
prompt = st.chat_input("请输入您的问题或需求...")
if prompt:  # prompt不为空时，显示用户输入的内容
    st.chat_message("user").write(prompt)
    print("调用大模型，提示词：", prompt)
    # 将用户输入的消息添加到会话状态中
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 调用ai大模型
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ],
        stream=True
    )

    # 输出大模型的结果(非流式输出)
    # print("大模型返回结果：", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    
    # 流式输出大模型的结果
    response_messages = st.empty() # 创建一个空的占位符，用于显示流式输出的消息
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_messages.write(full_response)

    # 保存大模型的结果到会话状态中
    st.session_state.messages.append({"role": "assistant", "content": full_response})
