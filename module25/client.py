import os
import requests
import streamlit as st
from streamlit import success


st.set_page_config(page_title='Movies', layout='wide', page_icon='🎬')
st.title('🎬 Movies')

with st.sidebar:
    st.header("API Configuration")
    api_url=st.text_input("FastAPI base URL", value='http://127.0.0.1:8000').strip().rstrip("/")

    operation=st.radio('Operation ', ['View all Movie', 'Find a Movie', 'Add a Movie','Update a Movie', 'Delete a Movie'])

def api_request(method,endpoint,payload=None):
    if not  api_url:
        st.error("Enter the FastAPI base URL in the sidebar.")
        return False, None

    response=requests.request(method=method,url=f"{api_url}{endpoint}", json=payload)

    try:
        data=response.json()
    except ValueError as e:
        data=response.text
    return True, data

def movie_field(prefix):
    title=st.text_input("Tittle", key=f"{prefix}_title")
    director=st.text_input("Tittle", key=f"{prefix}_director")
    genre=st.text_input("Tittle", key=f"{prefix}_genre")
    year=st.number_input("Tittle", key=f"{prefix}_year", min_value=1995,max_value=2026,value=2021, step=1)

    return {'title':title.strip(), 'director':director.strip(), 'genre':genre.strip(), 'year_of_release':int(year)}


def is_valid_movie(payload):
    if not (payload[field] for field in ('title', 'director', 'genre', 'year_of_release')):
        st.warning("All fields are required.")
        return False
    else:
        return True

if operation=='View all Movie':
    st.subheader("All Movies")
    st.button("Refresh")
    with st.spinner("Loading movies..."):
        success,movies=api_request(method='GET',endpoint='/movies')
        if success:
            if not movies:
                st.info("No movies found.")
            else:
                st.dataframe(movies, use_container_width=True,hide_index=True)
                st.caption(f"{len(movies)} movies found.")

elif operation=='Find a Movie':
    st.subheader("Find a Movie by ID")
    with st.form("find_movie_form"):
        movie_id=st.number_input("Movie ID", min_value=1, step=1, key='movie_id_field')
        submitted=st.form_submit_button("Find Movie")

    if submitted:
        success, movie=api_request(method='GET',endpoint=f"/movie/{int(movie_id)}")
        if success:
            if movie is None:
                st.info(f"No movie found with ID {movie_id}.")
            else:
                st.dataframe([movie], use_container_width=True, hide_index=True)


elif operation=='Add a Movie':
    st.subheader("Add a Movie")
    with st.form("add_movie_form"):
        payload=movie_field(prefix='add')
        submitted=st.form_submit_button("Create Movie")

        if submitted and is_valid_movie(payload):
            success, result=api_request(method='POST',endpoint='/movies',payload=payload)
            if success:
                st.success(f"New Movie with id {int(result)} created seccessfully")



elif operation=='Update a Movie':
    st.subheader("Update a Movie")
    st.caption("Enter the movie id and the replacment values")

    with st.form("update_movie_form"):
        movie_id=st.number_input("Movie ID", min_value=1, step=1, key='update_movie_id')
        payload=movie_field(prefix='update')
        submitted = st.form_submit_button("Update Movie")

    if submitted and is_valid_movie(payload):
        payload['id']=int(movie_id)
        success, result=api_request('PUT', f"/movies/{payload['id']}",payload)
    if success:
        st.success(result)
    else:
        st.warning("Something went wrong!!!!!!!!!!!!!!!.")



elif operation=='Delete a Movie':
    st.subheaer("Delete a Movie")
    with st.form("delete_movie_form"):
        movie_id=st.number_input("Movie ID", min_value=1, step=1, key='delete_movie_id')
        comfirm=st.checkbox("I can Comfirm that I want to delete a movie")
        submitted= st.form_submit_button("Delete Movie")

    if submitted and comfirm:
        success, result = api_request('DELETE', f"/movies/{int(movie_id)}",)
        if success:
            st.success(result)
    else:
        st.warning("Please comfirm deletion before continuing!!!!!!!")








