import streamlit as st
from openai import OpenAI
def analyze_text(text, key):
      client = OpenAI(
        api_key=key,
        base_url="https://api.deepseek.com"
)
    
      prompt = f"""
      你是一位精通中日能源政策的专家。
      请分析以下被三引号包裹的日文文本：
      '''{text}'''
    
      请完成以下任务：
      1. 【摘要】：用中文概括核心内容（不超过100字）。
      2. 【关键词】：提取3个关键的能源术语（日文原文 + 中文解释）。
      3. 【洞察】：这就事对中国新能源市场有什么启示？
    
      请直接输出结果，使用 Markdown 格式。
      """

    
      response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}]
      )
      return response.choices[0].message.content
st.set_page_config(page_title="中日能源情报助手")
st.title(" 中日能源资讯 AI 助手")
with st.sidebar:
    api_key = st.text_input("请输入 OpenAI API Key", type="password")
    st.markdown("---")
    st.markdown("由 **蒋俊昊** 构建")
input_text = st.text_area("请粘贴日文能源新闻/技术文档：", height=200)

if st.button("开始分析"):
    if not api_key:
        st.error("请先在左侧输入 API Key！")                      
    elif not input_text:
        st.warning("请先输入要分析的文本！")
    else:
        st.success("正在分析中，请稍候...")
        try:
            result = analyze_text(input_text, api_key)
            st.markdown("###  分析报告")
            st.markdown(result)
        except Exception as e:
            st.error(f"发生错误：{e}")