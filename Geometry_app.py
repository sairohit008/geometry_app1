import streamlit as st
import time

def triangle_perimeter(a,b,c):
    return a+b+c

def triangle_area(a,b,c):
    s = (a+b+c)/2
    area = (s*(s-a)*(s-b)*(s-c))**(1/2)
    return area

def square_perimeter(side):
    return 4*side

def square_area(side):
    return side**2

def rectangle_perimeter(l,b):
    return 2*(l+b)

def rectangle_area(l,b):
    return l*b

def circle_perimeter(ra):
    return 2*(22/7)*ra

def circle_area(ra):
    return (22/7)*(ra**2)


# 3D Objects

def cone_tsa(r,l):
    return((22/7)*r*(r+l))

def cone_vol(r,l):
    return (1/3)*(22/7)*(r**2)*((l**2)-(r**2)**(1/2))

def cube_tsa(s):
    return 6*(s**2)

def cube_vol(s):
    return s**3

def cuboid_tsa(l,b,h):
    return 2*(1*b+b*h+h*l)

def cuboid_vol(l,b,h):
    return l*b*h

def sphere_tsa(r):
    return 4*(22/7)*(r**2)

def cylinder_tsa(r,h):
    return 2*(22/7)*r*(h+r)

def cylinder_vol(r,h):
    return (22/7)*(r**2)*h

st.title('Geometry Calculator')

st.header('2D Shapes')
##########################################################

st.subheader('Triangle')

col1,col2 = st.columns([1,3])

with col1:
    a = st.number_input('side 1:')
    b = st.number_input('side 2:')
    c = st.number_input('side 3:')

colA,colB = st.columns(2)

with colA:
    st.metric('Perimeter',triangle_perimeter(a,b,c))

with colB:
    st.metric('Area',round(triangle_area(a,b,c)))

##########################################################
st.divider()

st.subheader('Square')

col1s,col2s = st.columns([1,3])

with col1s:
    s = st.number_input('Side: ')

colAs,colBs = st.columns(2)

with colAs:
    st.metric('Perimeter',square_perimeter(s))

with colBs:
    st.metric('Area',square_area(s))

##########################################################
st.divider()

st.subheader('Rectangle')

col1r,col2r = st.columns([1,3])

with col1r:
    l = st.number_input('Length: ')
    b = st.number_input('Breadth: ')

colAr,colBr = st.columns(2)

with colAr:
    st.metric('Perimeter',rectangle_perimeter(l,b))

with colBr:
    st.metric('Area',rectangle_area(l,b))

##########################################################
st.divider()

st.subheader('Circle')

col1c,col2c = st.columns([1,3])

with col1c:
    r = st.number_input('Radius: ')

colAc,colBc = st.columns(2)

with colAc:
    st.metric('Perimeter',round(circle_perimeter(r)))

with colBc:
    st.metric('Area',round(circle_area(r)))

##########################################################




