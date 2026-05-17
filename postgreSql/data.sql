INSERT INTO users (name, username, email, password_hash, avatar_url)
VALUES ('Pedro', 'pedro', 'pedro@email.com', 'senha_hash_aqui', NULL)
ON CONFLICT (email) DO NOTHING;
