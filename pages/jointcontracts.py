import streamlit as st

from PIL import Image

# st.write("E(Last survivor) + E(Joint) = E(Person 1) + E(Person 2)")

# st.write("")

st.markdown("<p style='font-size:24px'>E(Last survivor) + E(Joint) = E(Person 1) + E(Person 2)",unsafe_allow_html=True)

equation_img = Image.open("image.png")

st.image(equation_img,caption = "Formula",width = 600)
# st.markdown(")",unsafe_allow_html=True)

# st.markdown("""<p style='font-size:24px;'>A<span style="position: relative; display:inline-block;"><span style="position: absolute; top: -1em; left: 0; font-size: 0.8em;">&#770;</span><sub>(x:y)</sub></span>+ A<sub>x</sub> + A<sub>y</sub></p>""", unsafe_allow_html=True)

col1,col2,col3,col4 = st.columns(4)

num1 = col1.number_input("joint",value = 0)
num2 = col2.number_input("last survivor",value = 0)
num3 = col3.number_input("person 1",value = 0)
num4 = col4.number_input("person 2",value = 0)

st.markdown("<p style='font-size:18px'>Note: This applies to both continuous and discrete contracts",unsafe_allow_html=True)


