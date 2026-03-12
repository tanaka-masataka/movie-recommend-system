import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity

# ml-project内のdatasetフォルダにあるmovies.csvとratings.csvを読み込む
movies = pd.read_csv("dataset/movies.csv")
ratings = pd.read_csv("dataset/ratings.csv")

# pivot_tableを利用してユーザーと映画の行列を作成する
matrix = ratings.pivot_table(
    index = "userId",
    columns = "movieId",
    values = "rating"
)

# 欠損値を0で埋める
matrix = matrix.fillna(0)

# コサイン類似度を利用して映画の類似度を計算する
similarity = cosine_similarity(matrix.T)

# 類似度をDataFrameに変換する
similarity_df = pd.DataFrame(
    similarity, 
    index = matrix.columns,
    columns = matrix.columns
)

# 映画のタイトルを入力すると、類似した映画をn件返す関数を定義する
def recommend(movie_title, n= 10):
    
    # 映画のタイトルから映画のIDを取得する
    movie_id = movies[movies["title"] == movie_title]["movieId"].values[0]
    
    # 類似度の高い映画を取得する。類似度の高い順にソートして、上位n件を取得する
    similar_movies = similarity_df[movie_id].sort_values(ascending = False)

    # 類似度の高い映画のIDを取得する
    similar_movies = similar_movies.iloc[1:n+1]

    # 類似度の高い映画のIDから映画のタイトルを取得する
    result = movies[movies["movieId"].isin(similar_movies.index)]

    # 類似度の高い映画のタイトルをリストで返す
    return result["title"].tolist()

# テストコード
if __name__ == "__main__":
    recommendations = recommend("Toy Story (1995)")
    
    # 類似度の高い映画のタイトルを出力する
    for movie in recommendations:
        print(movie)


