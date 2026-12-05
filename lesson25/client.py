import os
import requests
import streamlit as st

st.set_page_config(page_title='Movies',layout='wide',page_icon='👾')
st.title("Movies")

with st.sidebar:
    st.header("API configuration")
    api_url=st.text_input("FastAPI base URL",value="http://127.0.0.1:8000").strip().rstrip("/")

    operation=st.radio('Operation', ['View All Movies','Find a Movie','Add a Movie',"Update Movie","Delete Movie"])

def api_request(method,endpoint,payload=None):
    if not api_url:
        st.error("Enter the FastAPI URL in the sidebar")
        return False,None

    response=requests.request(method=method,url=f"{api_url}{endpoint}",json=payload)

    try:
        data=response.json()
    except ValueError as e:
        data=response.text
        return True,data

def movie_fields(prefix):
    title=st.text_input("Title",kry=f"{prefix}_title")
    director = st.text_input("Director", kry=f"{prefix}_Director")
    genre = st.text_input("Genre", kry=f"{prefix}_genre")
    year = st.text_input("Year of Release", kry=f"{prefix}_year",min=1995,max=2026,value=2021,step=1,)

    return {'title':title.strip(),'director':director.strip(),'genre':genre.strip(),'year_of_release':int(year),}

def is_valid_movie(payload):
    if not all(payload[field] for field in ('title','genre','director','year_of_release')):
        st.warning("All fields are mandatory to fill")
        return False
    else:
        return True

if operation=='View All Movies':
    st.subheader("All Movies")
    st.button("Refresh")
    with st.spinner("Loading movies..."):
       success,movies=api_request(method="GET",endpoint='/movies/')
       if success:
           if not movies:
               st.info("No movies found")
           else:
               st.dataframe(movies,use_container_width=True,hide_index=True)
               st.caption(f"{len(movies)} movies found.")

elif operation=='Find a Movie':
    st.subheader("Find a movie by it's ID")
    with st.form("find_movie_form"):
        movie_id=st.number_input("Movie ID",min=1,step=1,key='movie_id_field')
        submitted=st.form_submit_button("Find movie")


if submitted:
    success,movie=api_request('GET,f"/movie/{int(movie_id)}')
    if success:
        if movie is None:
            st.info("No movie found with this ID")
        else:
            st.dataframe([movie],use_container_width=True,hide_index=True)

elif operation=="Add a Movie":
    st.subheader("Add a Movie")
    with st.form("add_movie_form"):
        payload=movie_fields('add')
        submitted=st.form_submit_button("Create Movie")

        if submitted and is_valid_movie(payload):
            success,result=api_request("POST","/movie/",payload)
            if success:
                st.success(f"New movie with id {int(result)} created successfully!")

elif operation=='Update Movie':
    st.subheader("Update a Movie")

    st.caption("Enter the movie ID and all the replacement values")

    with st.form("update_movie_form"):
        movie_id=st.number_input("Movie ID",min=1,step=1,key="update_movie_id")
        payload=movie_fields("update")
        submitted=st.form_submit_button("Update Movie")

    if submitted and is_valid_movie(payload):
        payload['id']=int(movie_id)

    success,result=api_request('PUT',f"/movies{payload['id']}",payload)
    if success:
        st.success(result)
    else:
        st.warning("Something went wrong!")

elif operation=="delete movie":
    st.subheader("Delete a movie")
    with st.form("delete_movie_form"):
        movie_id=st.number_input("Movie ID",min=1,step=1,key='delete_movie_id')
        confirm=st.checkbox("I can confirm I want to delete this movie")
        submitted=st.form_sumbit_button("Delete Movie")

    if submitted and confirm:
        success,result=api_request('DELETE',f'/movie/'
        if success:
            st.success(result)
        else:
            st.warning("Please confirm deletion before continuing!")

