CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(100) NOT NULL,
    secret VARCHAR(200) NOT NULL
);

INSERT INTO users (username, password, secret) VALUES
    ('alice', 'azerty123', 'Rien à signaler.'),
    ('bob', 'Passw0rd!', 'Réunion de service lundi à 9h.'),
    ('admin', 'xZ9#kL2$vQ8pW', 'CIEL{sql_1njection_b4sique}');