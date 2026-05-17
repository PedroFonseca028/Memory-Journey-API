INSERT INTO users (name, username, email, password_hash, bio, avatar_url)
VALUES
    ('Pedro', 'pedro', 'pedro@email.com', 'senha_hash_aqui', 'Usuario de teste', NULL),
    ('Maria', 'maria', 'maria@email.com', 'senha_hash_aqui', 'Outro usuario de teste', NULL)
ON CONFLICT (email) DO NOTHING;
