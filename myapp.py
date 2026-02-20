import streamlit as st
import pandas as pd
import numpy as np

st.title('My First Streamlit App')

st.write('Hello, *World!* :sunglasses:')

st.text('This is a text.')
name=st.text_input('What is your name?')
if st.button('Submit'):
    st.success(f'Hello, {name}!')

#displaying data and charts
df=pd.DataFrame({
    'first column': [1,2,3,4],
    'second column': [10,20,30,40]

    
})
st.write(df)
st.line_chart(df)

#media layout and advance widget
st.sidebar.title('Sidebar Title')
st.image('https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png')
st.video('https://youtu.be/MBKgWORXkYk?si=gUX1d9jDpTJPfdgY')
st.checkbox('Check me')
st.multiselect('Select', ['Option 1', 'Option 2', 'Option 3'])

st.title('My First Streamlit App')
st.header('This is a header')
st.subheader('This is a subheader')
st.markdown('This is a markdown')
st.code('print("Hello, World!")')
st.text_input('Enter your name')
st.text_area('Enter your text')
st.number_input('Enter a number')
st.slider('Select a value', 0, 10)
st.selectbox('Select an option', ['Option 1', 'Option 2', 'Option 3'])
st.multiselect('Select multiple options', ['Option 1', 'Option 2', 'Option 3'])
st.radio('Select an option', ['Option 1', 'Option 2', 'Option 3'])
st.button('Click me')
st.checkbox("Check me", key="check1")
st.checkbox("Check me", key="check2")
