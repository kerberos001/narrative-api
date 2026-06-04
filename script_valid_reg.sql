
-- Script para contar registros en cada tabla del RPG
SELECT 'category' AS tabla, COUNT(*) AS total_registros FROM category
UNION ALL
SELECT 'players', COUNT(*) FROM players
UNION ALL
SELECT 'physical_status', COUNT(*) FROM physical_status
UNION ALL
SELECT 'npcs', COUNT(*) FROM npcs
UNION ALL
SELECT 'social_relationships', COUNT(*) FROM social_relationships
UNION ALL
SELECT 'story_milestones', COUNT(*) FROM story_milestones
UNION ALL
SELECT 'ai_logs', COUNT(*) FROM ai_logs
UNION ALL
SELECT 'llm_narrative', COUNT(*) FROM llm_narrative
UNION ALL
SELECT 'llm_narrative_options', COUNT(*) FROM llm_narrative_options
UNION ALL
SELECT 'llm_memory', COUNT(*) FROM llm_memory;


SELECT relname AS tabla, n_live_tup AS total_estimado
FROM pg_stat_user_tables
WHERE relname IN (
    'category', 'players', 'physical_status', 'npcs', 
    'social_relationships', 'story_milestones', 'ai_logs', 
    'llm_narrative', 'llm_narrative_options', 'llm_memory'
)
ORDER BY total_estimado DESC;


--DELETE FROM players WHERE user_name = 'xxxxxx';

--DELETE FROM npcs;