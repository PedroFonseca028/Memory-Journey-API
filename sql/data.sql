INSERT INTO users (name, email, password, avatar_url)
VALUES ('Pedro', 'pedro@email.com', 'senha_hash_aqui', NULL);

INSERT INTO posts (user_id, title, location, travel_date)
VALUES (
    (SELECT id FROM users WHERE email = 'pedro@email.com'),
    'Viagem para São Paulo',
    'São Paulo',
    '2025-07-10'
);