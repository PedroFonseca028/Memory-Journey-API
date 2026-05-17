from pymongo import ReturnDocument

from app.database.mongo import posts_collection
from app.models.post_model import Comment, CommentCreate, PostCreate, PostModel, PostUpdate


class PostService:
    async def create_post(self, data: PostCreate):
        post = PostModel(**data.model_dump())
        document = post.model_dump()

        await posts_collection.insert_one(document)
        document.pop("_id", None)

        return document

    async def list_posts(
        self,
        skip: int = 0,
        limit: int = 20,
        user_id: str | None = None,
        localizacao: str | None = None
    ):
        query = {}

        if user_id:
            query["userId"] = user_id

        if localizacao:
            query["localizacao.nome"] = localizacao

        cursor = (
            posts_collection
            .find(query, {"_id": 0})
            .sort("data", -1)
            .skip(skip)
            .limit(limit)
        )

        return await cursor.to_list(length=limit)

    async def get_post(self, post_id: str):
        return await posts_collection.find_one(
            {"id": post_id},
            {"_id": 0}
        )

    async def update_post(self, post_id: str, data: PostUpdate):
        update_data = data.model_dump(exclude_unset=True)

        if not update_data:
            return await self.get_post(post_id)

        return await posts_collection.find_one_and_update(
            {"id": post_id},
            {"$set": update_data},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER
        )

    async def delete_post(self, post_id: str):
        result = await posts_collection.delete_one({"id": post_id})

        return result.deleted_count > 0

    async def add_comment(self, post_id: str, data: CommentCreate):
        comment = Comment(**data.model_dump())

        post = await posts_collection.find_one_and_update(
            {"id": post_id},
            {"$push": {"comentarios": comment.model_dump()}},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER
        )

        return post

    async def delete_comment(self, post_id: str, comment_id: str):
        post = await posts_collection.find_one_and_update(
            {"id": post_id},
            {"$pull": {"comentarios": {"id": comment_id}}},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER
        )

        return post

    async def like_post(self, post_id: str):
        return await posts_collection.find_one_and_update(
            {"id": post_id},
            {"$inc": {"likesCount": 1}},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER
        )

    async def unlike_post(self, post_id: str):
        post = await posts_collection.find_one_and_update(
            {"id": post_id, "likesCount": {"$gt": 0}},
            {"$inc": {"likesCount": -1}},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER
        )

        if post:
            return post

        return await self.get_post(post_id)
