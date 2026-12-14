-- Returns: username, session_count, activity_level, platform_type.
SELECT 
    username,
    session_count, 
    CASE
        WHEN session_count BETWEEN 10 AND 49 THEN 'Casual'
        WHEN session_count < 10 THEN 'Dormant'
        ELSE 'Power'
    END AS activity_level, 
    CASE 
        WHEN platform IN ('ios', 'android') THEN 'Mobile'
        WHEN platform IN ('web', 'desktop') THEN 'Desktop'
        ELSE 'Other'
    END AS platform_type, 
FROM user_sessions
ORDER BY 
    CASE
        WHEN session_count BETWEEN 10 AND 49 THEN 2
        WHEN session_count < 10 THEN 3
        ELSE 1
    END, 
    username;