(:User {id: "1"})-[:FOLLOWS]->(:User {id: "2"})

(:User {id: "1"})-[:LIKED]->(:Post {id: "post123"})

(:User)-[:VISITED {data: "2026-05-10"}]->(:Location {nome: "Paris"})