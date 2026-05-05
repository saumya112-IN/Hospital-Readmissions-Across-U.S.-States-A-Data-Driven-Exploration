-- Setting search path.
SET SEARCH_PATH TO [schema];

-- Create clean table for hospital raw data...
CREATE TABLE hospitals_clean (
	provider_id						TEXT,
	hospital_name					TEXT,
	address							TEXT,
	city							TEXT, 
	state							TEXT,
	state_fips_code					TEXT,
	zip_code						TEXT,
	county_name						TEXT,
	county_fips_code				TEXT,
	measure_name					TEXT,
	measure_id						TEXT,
	compared_to_national			TEXT,
	number_of_patients				INTEGER,
	number_of_patients_returned	INTEGER,
	measure_start_date				DATE,
	measure_end_date				DATE,
	icd10_code						TEXT,
	icd10_description				TEXT
);


-- Cleaning...
CREATE OR REPLACE FUNCTION capitalize_compared_to_national() RETURNS TRIGGER AS $$
BEGIN
    NEW.compared_to_national := UPPER(NEW.compared_to_national);

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;


-- Trigger before insertion...
CREATE TRIGGER capitalize_compared_to_national_trigger
BEFORE INSERT ON hospitals_clean
FOR EACH ROW
EXECUTE PROCEDURE capitalize_compared_to_national();


-- Date insertion to hospitals clean...
INSERT INTO hospitals_clean (
    provider_id, hospital_name, address, city, state, state_fips_code, zip_code,
    county_name, county_fips_code, measure_name, measure_id,
    compared_to_national, number_of_patients, number_of_patients_returned, measure_start_date,
    measure_end_date, icd10_code, icd10_description
)
SELECT 
    provider_id, hospital_name, address, city, state, state_fips_code, zip_code,
    county_name, county_fips_code, measure_name, measure_id,
    compared_to_national, number_of_patients, number_of_patients_returned, measure_start_date,
    measure_end_date, icd10_code, icd10_description
FROM by_hospital_raw;