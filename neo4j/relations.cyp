CREATE CONSTRAINT user_id_unique IF NOT EXISTS
FOR (u:User)
REQUIRE u.id IS UNIQUE;

CREATE CONSTRAINT post_id_unique IF NOT EXISTS
FOR (p:Post)
REQUIRE p.id IS UNIQUE;

CREATE CONSTRAINT location_nome_unique IF NOT EXISTS
FOR (l:Location)
REQUIRE l.nome IS UNIQUE;

/* Relacionamentos usados pela API */

MERGE (:User {id: "user-1"})
MERGE (:User {id: "user-2"})
MERGE (:Post {id: "post-1"})
MERGE (:Location {nome: "Paris", pais: "Franca"});

MATCH (u1:User {id: "user-1"}), (u2:User {id: "user-2"})
MERGE (u1)-[:FOLLOWS]->(u2);

MATCH (u:User {id: "user-1"}), (p:Post {id: "post-1"})
MERGE (u)-[:LIKED]->(p);

MATCH (u:User {id: "user-1"}), (p:Post {id: "post-1"}), (l:Location {nome: "Paris"})
MERGE (p)-[:AT_LOCATION]->(l)
MERGE (u)-[:VISITED {postId: "post-1", data: "2026-05-10T12:00:00"}]->(l);
