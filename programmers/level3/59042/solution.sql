SELECT outs.animal_id, outs.name
FROM animal_outs AS outs
WHERE animal_id NOT IN (
    SELECT ins.animal_id
    FROM animal_ins AS ins
)
ORDER BY outs.animal_id ASC;
