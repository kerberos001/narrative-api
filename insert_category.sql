-- ==========================================
-- 1. GÉNERO: TERROR (Padre e Hijos)
-- ==========================================
-- Registro Padre
INSERT INTO category (type, parent_type, name, description)
VALUES ('TER', NULL, 'Terror', 'Películas y contenido de terror general.');

-- Registros Hijos (Tramas para el LLM)
INSERT INTO category (type, parent_type, name, description)
VALUES 
('TER_SLASHER', 'TER', 'Slasher', 'Genera una trama de terror slasher donde un asesino enmascarado acecha a un grupo de jóvenes en un lugar aislado. Enfatiza el suspenso, los tropos clásicos del género y la supervivencia.'),
('TER_PARANOR', 'TER', 'Terror Paranormal', 'Genera una trama de terror paranormal o de posesiones. Enfócate en una atmósfera opresiva, casas embrujadas, manifestaciones sutiles que escalan a eventos violentos y la investigación del origen del mal.');


-- ==========================================
-- 2. GÉNERO: ROMANCE (Padre e Hijos)
-- ==========================================
-- Registro Padre
INSERT INTO category (type, parent_type, name, description)
VALUES ('ROM', NULL, 'Romance', 'Películas y contenido romántico.');

-- Registros Hijos (Tramas para el LLM)
INSERT INTO category (type, parent_type, name, description)
VALUES 
('ROM_ENEMIES', 'ROM', 'Enemies to Lovers', 'Genera una historia romántica del tropo "Enemies to Lovers". Los protagonistas compiten o se odian inicialmente por razones profesionales o personales, pero situaciones forzadas revelan su química y vulnerabilidad.'),
('ROM_COMEDY', 'ROM', 'Comedia Romántica', 'Genera una trama de comedia romántica ligera y divertida. Incluye malentendidos graciosos, un ritmo ágil, personajes secundarios carismáticos y un tierno final feliz.');


-- ==========================================
-- 3. GÉNERO: ACCIÓN (Padre e Hijos)
-- ==========================================
-- Registro Padre
INSERT INTO category (type, parent_type, name, description)
VALUES ('ACC', NULL, 'Acción', 'Películas y contenido de acción y adrenalina.');

-- Registros Hijos (Tramas para el LLM)
INSERT INTO category (type, parent_type, name, description)
VALUES 
('ACC_VENGAN', 'ACC', 'Venganza', 'Genera una trama de acción centrada en la venganza pura. El protagonista, un ex-experto en combate o alguien común llevado al límite, busca desmantelar una organización criminal tras sufrir una pérdida personal.'),
('ACC_ESPINA', 'ACC', 'Espionaje', 'Genera una trama de espionaje internacional y acción táctica. Involucra secretos de estado, giros de tuerca donde no se sabe quién es el traidor, persecuciones y tecnología avanzada.');


-- ==========================================
-- 4. GÉNERO SUGERIDO: CIENCIA FICCIÓN / FANTASÍA (Padre e Hijos)
-- ==========================================
-- Registro Padre
INSERT INTO category (type, parent_type, name, description)
VALUES ('CYF', NULL, 'Ciencia Ficción y Fantasía', 'Contenido de mundos imaginarios, futuros alternativos y magia.');

-- Registros Hijos (Tramas para el LLM)
INSERT INTO category (type, parent_type, name, description)
VALUES 
('CYF_CYBER', 'CYF', 'Cyberpunk', 'Genera una historia de ciencia ficción cyberpunk. El trasfondo debe ser una megalópolis distópica dominada por megacorporaciones, tecnología de implantes cibernéticos, lluvia constante y un antihéroe hacker o mercenario.'),
('CYF_DARKFAN', 'CYF', 'Fantasía Oscura', 'Genera una trama de fantasía oscura. El mundo debe tener reglas mágicas estrictas pero peligrosas, criaturas antiguas y un conflicto moral donde los héroes no son perfectos y el destino del mundo es sombrío.');