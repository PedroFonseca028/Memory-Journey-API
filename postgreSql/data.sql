INSERT INTO users (name, username, email, password_hash, bio, avatar_url)
VALUES
    ('Pedro', 'pedro', 'pedro@email.com', '$2b$12$33hC58ofEZiLQJ2LYFHKxOo.LVjdZQDMNBxVuc.cmj6iky8jFQxKe', 'Usuario de teste', NULL),
    ('Maria', 'maria', 'maria@email.com', '$2b$12$3xIL75Z/IstnO8xQwzN3uOPqPmUE9VuEP5dUevHkxMH47Gp9LqpIS', 'Outro usuario de teste', NULL)
ON CONFLICT (email) DO NOTHING;
