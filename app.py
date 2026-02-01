import streamlit as st
import pickle
import requests



movies = pickle.load(open("movies_list.pkl", 'rb'))
similarity = pickle.load(open("similarity.pkl", 'rb'))
movies_list = movies['title'].values

st.header("Movie Recommender system")
selectValue = st.selectbox("Select movie from dropdown", movies_list)

# i used TMDB to get the API key 
# i used postman to send requests to the URL 
def fetch_poster(movie_id):
   url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=6887d2465558f3ab3172c346a057cbe4&language=en-US&page=1"
   data = requests.get(url)
   data = data.json()
   poster_path = data.get('poster_path')
   full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
   return full_path

def recommand(movieName):
   index = movies[movies['title'] == movieName].index[0]

   distance = sorted(list(enumerate(similarity[index])), reverse=True, key = lambda vector:vector[1])

   recommend_movie = []
   recommend_poster =[]
   for i in distance[1:6]:
      movie_id = movies.iloc[i[0]].id
      recommend_movie.append(movies.iloc[i[0]].title)
      recommend_poster.append(fetch_poster(movie_id))
   return recommend_movie, recommend_poster

if st.button("Show recommend"):
  movie_recommend, movie_poster  = recommand(selectValue)
  col1,col2,col3,col4,col5 = st.columns(5)
  with col1:
     st.text(movie_recommend[0])
     st.image(movie_poster[0])

  with col2:
     st.text(movie_recommend[1])
     st.image(movie_poster[1])

  with col3:
     st.text(movie_recommend[2])
     st.image(movie_poster[2])

  with col4:
     st.text(movie_recommend[3])
     st.image(movie_poster[3])

  with col5:
     st.text(movie_recommend[4])
     st.image(movie_poster[4])

# TO RUN THE APP = streamlit run app.py 