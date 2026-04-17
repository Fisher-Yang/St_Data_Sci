import streamlit as st
import pandas as pd
import altair as alt
import numpy as np

st.markdown('# Day-2')
st.write('Hello world!')
st.markdown('---')

st.markdown('# Day-3')
st.header('st.button')
if st.button('Say hello'):
     st.write('Why hello there')
else:
     st.write('Goodbye')
st.markdown('---')

st.markdown('# Day-4')
st.markdown('## streamlit on cloud')
st.markdown('---')

st.markdown('# Day-5')
st.markdown("""
            除了能够输出文字，st.write() 命令还能够输出.. <br>
            输出字符串，类似于 st.markdown() <br>
            输出 Python 的 dict 字典对象 <br>
            输出 pandas DataFrame，将数据框显示为表格 <br>
            输出用 matplotlib、plotly、altair、graphviz、bokeh 等库所作的图表 <br>
            以及更多！（见 API 文档中对 st.write 的描述）
            """, unsafe_allow_html=True)

st.write('### 样例 1: 输出的是md文本')
st.write('Hello, *World!* :sunglasses:')
st.write('### 样例 2，直接输出数值，可以直接在write运算')
st.write(1234)
st.write('### 样例 3 直接输出df')
df = pd.DataFrame({
     'first column': [1, 2, 3, 4],
     'second column': [10, 20, 30, 40]
     })
st.write(df)
st.write('### 样例 4，write一次性完成文本，df，文本多项内容输出')
st.write('Below is a DataFrame:', df, 'Above is a dataframe.')
st.write('### 样例 5,显示alt绘图的结果')
df2 = pd.DataFrame(
     np.random.randn(200, 3),
     columns=['a', 'b', 'c'])
c = alt.Chart(df2).mark_circle().encode(
     x='a', y='b', size='c', color='c', tooltip=['a', 'b', 'c'])
st.write(c)
st.write(df2)
st.code('''df2 = pd.DataFrame(
               np.random.randn(200, 3),
               columns=['a', 'b', 'c'])
c = alt.Chart(df2).mark_circle().encode(
               x='a', y='b', size='c', color='c', tooltip=['a', 'b', 'c'])
st.write(c)
st.write(df2)''')