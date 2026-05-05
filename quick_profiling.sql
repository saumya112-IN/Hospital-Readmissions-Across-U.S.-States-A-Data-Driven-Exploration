-- Quick profiling... (read reference_hospital.pdf first)

SELECT * FROM bravo_group.by_hospital_raw

SELECT hospital_name FROM bravo_group.by_hospital_raw
GROUP BY 1
ORDER BY 1;

SELECT city, state FROM bravo_group.by_hospital_raw
GROUP BY 1, 2
ORDER BY 1, 2;


SELECT county_name, state FROM bravo_group.by_hospital_raw
GROUP BY 1, 2
ORDER BY 1, 2;


SELECT measure_name FROM bravo_group.by_hospital_raw
GROUP BY 1
ORDER BY 1;


SELECT measure_id FROM bravo_group.by_hospital_raw
GROUP BY 1
ORDER BY 1;


-- We needed to clean lower and upper case entries...
SELECT compared_to_national, COUNT(*) FROM bravo_group.by_hospital_raw
GROUP BY 1
ORDER BY 1;


-- All null, nothing can be taken, removed...
SELECT footnote_code, footnote_description FROM bravo_group.by_hospital_raw
GROUP BY 1, 2;


-- All nulls, we need to geocode, removed...
SELECT latitude, longitude FROM bravo_group.by_hospital_raw
GROUP BY 1, 2;


-- Could be usefull but it's just a clinical description, removed...
SELECT hcpcs_code, hcpcs_description FROM bravo_group.by_hospital_raw
GROUP BY 1, 2
ORDER BY 1, 2;


-- The denominator and score and others may not be very useful due to missing 
-- data and the lack of a formula to calculate the missing values and won't
-- help to answer our group questions.