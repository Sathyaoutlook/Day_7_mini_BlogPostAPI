from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

posts = []
post_id_counter = 1

class PostList(Resource):
    def get(self):
        return posts

    def post(self):
        global post_id_counter
        data = request.get_json()
        if "title" not in data or "content" not in data:
            return {"error": "Title and Content required"}, 400
        post = {
            "id": post_id_counter,
            "title": data["title"],
            "content": data["content"],
            "author": data.get("author", "")
        }
        posts.append(post)
        post_id_counter += 1
        return post, 201

class Post(Resource):
    def get(self, id):
        for post in posts:
            if post["id"] == id:
                return post
        return {"message": "Post not found"}, 404

    def put(self, id):
        data = request.get_json()
        for post in posts:
            if post["id"] == id:
                post["title"] = data.get("title", post["title"])
                post["content"] = data.get("content", post["content"])
                post["author"] = data.get("author", post["author"])
                return post
        return {"message": "Post not found"}, 404

    def delete(self, id):
        global posts
        posts = [post for post in posts if post["id"] != id]
        return {"message": "Post deleted"}

api.add_resource(PostList, "/posts")
api.add_resource(Post, "/posts/<int:id>")

if __name__ == "__main__":
    app.run()