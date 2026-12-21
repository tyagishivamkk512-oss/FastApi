from typing import Optional
from fastapi import FastAPI, Response, HTTPException, status
from fastapi.params import Body
from httpx import post
from httpx import post
from pydantic import BaseModel
import random
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True

try:
    conn = psycopg2.connect(host = 'localhost',database = 'mydatabase',
                             user = 'shivam_tyagi', password = '******') #here goes the password
    cursor = conn.cursor()
    print('Connection successful with database')

except Exception as e:
    print(f'Error: {e}')


my_posts = [{"title":"title of post 1",
             "content":"content of post 1",
             "id":1},
            {"title":"title of post 2",
             "content":"content of post 2",
             "id":2}]

def find_post(id):
    for i in my_posts:
        if i['id'] == id:
            return i

def find_post_index(id):
    for i,p in enumerate(my_posts):
        if p['id'] == id:
            return i

#Get all Posts
@app.get("/posts")
def get_posts():
    cursor.execute("""SELECT * FROM posts""")
    posts = cursor.fetchall()
    return {"data": posts}


#Create Post
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_posts(post : Post):
    cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""",
                   (post.title, post.content, post.published))
    new_post = cursor.fetchone()
    conn.commit()
    return {"data": new_post}

#Get specific Post
@app.get("/posts/{id}")
def get_post(id:int):
    cursor.execute("""SELECT * FROM posts WHERE id = %s""", (str(id),))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post with id: {id} wasn't found")
        #response.status_code = 404
        #return {f"post with id: {id} wasn't found"}

    return {"post details":post}


#Delete Post
@app.delete("/posts/{id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_post(id:int):
    cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""", (str(id),))
    deleted_post = cursor.fetchone()
    conn.commit()

    if not deleted_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} id does not exist!!")
    
    return {"message":"Post deleted successfully"}

#Update Post
@app.put("/posts/{id}")
def update_post(id:int, post : Post):
    cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",
                   (post.title, post.content, post.published, str(id)))
    updated_post = cursor.fetchone()
    conn.commit()

    if not updated_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} id does not exist!!")

    return {"data": updated_post}