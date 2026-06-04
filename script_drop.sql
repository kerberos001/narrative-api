-- PostgreSQL Script para eliminar el modelo del RPG - narrative-core-api

-- 1. Eliminar tablas subordinadas (las que dependen de otras)
DROP TABLE IF EXISTS llm_memory CASCADE;
DROP TABLE IF EXISTS llm_narrative_options CASCADE;
DROP TABLE IF EXISTS llm_narrative CASCADE;
DROP TABLE IF EXISTS ai_logs CASCADE;
DROP TABLE IF EXISTS story_milestones CASCADE;
DROP TABLE IF EXISTS social_relationships CASCADE;
DROP TABLE IF EXISTS physical_status CASCADE;

-- 2. Eliminar tablas independientes o base
DROP TABLE IF EXISTS npcs CASCADE;
DROP TABLE IF EXISTS players CASCADE;
DROP TABLE IF EXISTS category CASCADE;

-- 3. Opcional: Eliminar la extensión si ya no se requiere en la base de datos
DROP EXTENSION IF EXISTS "uuid-ossp";