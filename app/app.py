from fastapi import FastAPI, HTTPException
from httpx import post
from httpx import post
from app.schemas import PostCreate, PostResponse

app = FastAPI()


text_posts = {
    "1": {"title": "Post 1", "content": "This is content for post 1"},
    "2": {"title": "Post 2", "content": "This is content for post 2"},
    "3": {"title": "Post 3", "content": "This is content for post 3"},
    "4": {"title": "Post 4", "content": "This is content for post 4"},
    "5": {"title": "Post 5", "content": "This is content for post 5"},
    "6": {"title": "Post 6", "content": "This is content for post 6"},
    "7": {"title": "Post 7", "content": "This is content for post 7"},
    "8": {"title": "Post 8", "content": "This is content for post 8"},
    "9": {"title": "Post 9", "content": "This is content for post 9"},
    "10": {"title": "Post 10", "content": "This is content for post 10"},
    "11": {"title": "Post 11", "content": "This is content for post 11"},
    "12": {"title": "Post 12", "content": "This is content for post 12"},
    "13": {"title": "Post 13", "content": "This is content for post 13"},
    "14": {"title": "Post 14", "content": "This is content for post 14"},
    "15": {"title": "Post 15", "content": "This is content for post 15"}
}


@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts


@app.get("/posts/{id}")
def get_post(id: str):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="post not found")

    return text_posts.get(id)


@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    text_posts[int(max(text_posts.keys())) + 1] = new_post
    return new_post
