import streamlit as st

# 企鹅栖息岛屿的下拉选择框
island = st.selectbox('企鹅栖息的岛屿', options=['托尔森岛', '比斯科群岛', '德里姆岛'])
# 企鹅性别的下拉选择框
sex = st.selectbox('性别', options=['雄性', '雌性'])
# 喙的长度（毫米）的数字输入框
bill_length = st.number_input('喙的长度（毫米）', min_value=0.0)
# 喙的深度（毫米）的数字输入框
bill_depth = st.number_input('喙的深度（毫米）', min_value=0.0)
# 翅膀的长度（毫米）的数字输入框
flipper_length = st.number_input('翅膀的长度（毫米）', min_value=0.0)
# 身体质量（克）的数字输入框
body_mass = st.number_input('身体质量（克）', min_value=0.0)

# 展示用户输入的数据
st.write('用户输入的数据是：')
st.text([island, sex, bill_length, bill_depth, flipper_length, body_mass])
