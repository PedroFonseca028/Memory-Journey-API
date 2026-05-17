from uuid import UUID
from app.database.neo4j import get_neo4j_session


class FollowService:

    def follow(self, user_id: UUID, target_id: UUID):
        if str(user_id) == str(target_id):
            return False

        query = """
        MERGE (u:User {id: $user_id})
        MERGE (t:User {id: $target_id})
        MERGE (u)-[:FOLLOWS]->(t)
        """

        with get_neo4j_session() as session:
            session.run(
                query,
                user_id=str(user_id),
                target_id=str(target_id)
            )

        return True

    def unfollow(self, user_id: UUID, target_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})-[r:FOLLOWS]->(t:User {id: $target_id})
        DELETE r
        """

        with get_neo4j_session() as session:
            session.run(
                query,
                user_id=str(user_id),
                target_id=str(target_id)
            )

        return True

    def get_followers(self, user_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})<-[:FOLLOWS]-(f:User)
        RETURN f.id AS id
        """

        with get_neo4j_session() as session:
            result = session.run(query, user_id=str(user_id))

            return [record["id"] for record in result]

    def get_following(self, user_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})-[:FOLLOWS]->(f:User)
        RETURN f.id AS id
        """

        with get_neo4j_session() as session:
            result = session.run(query, user_id=str(user_id))

            return [record["id"] for record in result]

    def count_followers(self, user_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})<-[:FOLLOWS]-(f:User)
        RETURN count(f) AS total
        """

        with get_neo4j_session() as session:
            result = session.run(query, user_id=str(user_id)).single()

            return result["total"] if result else 0

    def count_following(self, user_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})-[:FOLLOWS]->(f:User)
        RETURN count(f) AS total
        """

        with get_neo4j_session() as session:
            result = session.run(query, user_id=str(user_id)).single()

            return result["total"] if result else 0
