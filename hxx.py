import streamlit as st

st.set_page_config(page_title='动物园',page_icon='🐈')

#图片数组
images=[
   {'url': 'https://animalcorner.org/wp-content/uploads/2015/02/british-wild-cat-1.jpg',
    'parm':'猫'},
   {'url':'https://image.petmd.com/files/styles/863x625/public/CANS_dogsmiling_379727605.jpg?w=1920&q=75',
     'parm':'狗'
    },
    {'url':'https://www.allaboutbirds.org/guide/assets/og/75712701-1200px.jpg',},
      {'parm':'鸟'},   ]
#将ind的值存储到streamlit的内存中,如果内存中没有ind,才要设置成0,否则不需要设置
if'ind' not in st.session_state:
    st.session_state['ind']=0


# define:定义
def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
    
# define:定义
def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
    
#st.image()总共两个参数，url:图片地址 caption:图片的备注
st.image(images[st.session_state['ind']]['url'], caption=images[st.session_state['ind']]['parm'])

#将一行分成两列
c1, c2 = st.columns(2)
with c1:
    #st.button()按钮, text:按钮的文字,on_click:点击按钮之后要做的事情
    st.button('上一张',on_click=nextImg,use_container_width=True)
    

with c2:
    #st.button()按钮, text:按钮的文字,on_click:点击按钮之后要做的事情
    st.button('下一张',on_click=nextImg)

