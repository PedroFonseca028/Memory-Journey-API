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

    def delete_user(self, user_id: UUID):
        query = """
        MATCH (u:User {id: $user_id})
        DETACH DELETE u
        """

        with get_neo4j_session() as session:
            session.run(query, user_id=str(user_id))

        return True

    def create_post_visit(self, user_id: str, post_id: str, descricao: str, localizacao, data):
        location_name = None
        location_country = None

        if localizacao:
            location_name = localizacao.get("nome")
            location_country = localizacao.get("pais")

        query = """
        MERGE (u:User {id: $user_id})
        MERGE (p:Post {id: $post_id})
        SET p.userId = $user_id,
            p.descricao = $descricao,
            p.data = $data
        WITH u, p
        WHERE $location_name IS NOT NULL
        MERGE (l:Location {nome: $location_name})
        SET l.pais = $location_country
        MERGE (p)-[:AT_LOCATION]->(l)
        MERGE (u)-[v:VISITED {postId: $post_id}]->(l)
        SET v.data = $data
        """

        with get_neo4j_session() as session:
            session.run(
                query,
                user_id=str(user_id),
                post_id=str(post_id),
                descricao=descricao,
                location_name=location_name,
                location_country=location_country,
                data=data.isoformat() if hasattr(data, "isoformat") else str(data)
            )

        return True

    def delete_post(self, post_id: str):
        query = """
        MATCH (p:Post {id: $post_id})
        DETACH DELETE p
        """

        with get_neo4j_session() as session:
            session.run(query, post_id=str(post_id))

        return True

    def like_post(self, user_id: UUID, post_id: str):
        query = """
        MERGE (u:User {id: $user_id})
        MERGE (p:Post {id: $post_id})
        WITH u, p
        OPTIONAL MATCH (u)-[existing:LIKED]->(p)
        WITH u, p, existing IS NULL AS created
        MERGE (u)-[:LIKED]->(p)
        RETURN created
        """

        with get_neo4j_session() as session:
            result = session.run(
                query,
                user_id=str(user_id),
                post_id=str(post_id)
            ).single()

            return bool(result["created"]) if result else False

    def unlike_post(self, user_id: UUID, post_id: str):
        query = """
        MATCH (u:User {id: $user_id})-[r:LIKED]->(p:Post {id: $post_id})
        WITH r
        LIMIT 1
        DELETE r
        RETURN 1 AS removed
        """

        with get_neo4j_session() as session:
            result = session.run(
                query,
                user_id=str(user_id),
                post_id=str(post_id)
            ).single()

            return bool(result and result["removed"])
