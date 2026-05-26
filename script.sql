-- PostgreSQL Script para el Backend del RPG
-- Nombre sugerido para la carpeta: narrative-core-api

-- Extensión para IDs únicos (opcional, pero recomendada)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. TABLA DE JUGADORES (Datos principales y reloj)
CREATE TABLE players (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_name VARCHAR(50) NOT NULL,
    name VARCHAR(100) NOT NULL,
    age INTEGER NOT NULL,
    money INTEGER DEFAULT 0,
    current_luck INTEGER DEFAULT 10, -- Valor de 1 a 20
    current_day INTEGER DEFAULT 1,
    current_hour INTEGER DEFAULT 8,  -- 0 a 23
    final_goal TEXT,                 -- Ej: "Buy the house"
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. ESTADO FÍSICO (Salud y penalizadores)
CREATE TABLE physical_status (
    player_id UUID PRIMARY KEY REFERENCES players(id) ON DELETE CASCADE,
    hp INTEGER DEFAULT 100,
    energy INTEGER DEFAULT 100,
    is_sick BOOLEAN DEFAULT FALSE,
    illness_type VARCHAR(50),
    luck_debuff INTEGER DEFAULT 0,   -- Cuánto resta a la suerte por estar mal
    last_meal_day INTEGER DEFAULT 1  -- Para control de hambre
);

-- 3. PNJs Y RELACIONES (Memoria social)
CREATE TABLE npcs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    occupation VARCHAR(50),
    base_personality TEXT
);

CREATE TABLE social_relationships (
    id SERIAL PRIMARY KEY,
    player_id UUID REFERENCES players(id) ON DELETE CASCADE,
    npc_id UUID REFERENCES npcs(id) ON DELETE CASCADE,
    affection_level INTEGER DEFAULT 0, -- -100 a 100
    is_acquainted BOOLEAN DEFAULT FALSE,
    context_notes TEXT,                -- "Le robó", "Es su jefe", etc.
    UNIQUE(player_id, npc_id)
);

-- 4. HITOS DE HISTORIA (Control de objetivos)
CREATE TABLE story_milestones (
    id SERIAL PRIMARY KEY,
    player_id UUID REFERENCES players(id) ON DELETE CASCADE,
    milestone_name VARCHAR(100) NOT NULL, -- Ej: "Get a job", "Save 2000"
    is_completed BOOLEAN DEFAULT FALSE,
    money_required INTEGER DEFAULT 0,
    blocks_ending BOOLEAN DEFAULT TRUE
);

-- 5. REGISTRO DE ia (Memoria)
CREATE TABLE ai_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    player_id UUID REFERENCES players(id) ON DELETE CASCADE,
    prompt JSONB NOT NULL,
    response JSONB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 6. MEMORIA LLM (Contexto persistente)
CREATE TABLE llm_memory (
    player_id UUID PRIMARY KEY REFERENCES players(id) ON DELETE CASCADE,
    narrative_id UUID,
    narrative TEXT,        -- trama
    narrative_summary TEXT,        -- Resumen destilado de la trama
    world_rules TEXT,              -- Reglas fijas del escenario
    options JSONB DEFAULT '[]'::jsonb, -- Opciones
    recent_chat_window JSONB DEFAULT '[]'::jsonb -- Últimos 5-10 mensajes
);

-- 7. NARRATIVE LLM (Contexto persistente)
CREATE TABLE llm_narrative (
    id UUID PRIMARY KEY,
    player_id UUID REFERENCES players(id) ON DELETE CASCADE,
    narrative TEXT        -- trama
);

-- 8. OPTIONS NARRATIVE LLM (Contexto persistente)
CREATE TABLE llm_narrative_options (
    id SERIAL PRIMARY KEY,
    narrative_id UUID REFERENCES llm_narrative(id) ON DELETE CASCADE,
    description TEXT,        -- trama
    hp INTEGER ,
    energy INTEGER ,
    money INTEGER 
);


-- Comentarios para documentación técnica
COMMENT ON COLUMN players.current_luck IS 'Recalculado por el backend en cada turno antes de llamar al LLM';
COMMENT ON COLUMN llm_memory.narrative_summary IS 'Actualizado periódicamente por la IA para evitar saturación de tokens';