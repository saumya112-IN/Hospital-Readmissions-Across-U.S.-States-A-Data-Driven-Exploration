--======================================================================================
--																						==
--								GROUP BRAVO - PROJECT									==
--																						==
--======================================================================================

-- https://www.johnsnowlabs.com/

--======================================================================================
--																						==
--								GROUP BRAVO - Questions									==
--																						==
--======================================================================================


-- Creating schema and setting search path.
DROP SCHEMA IF EXISTS [schema] CASCADE;
CREATE SCHEMA [schema];
SET SEARCH_PATH TO [schema];


-- create hospital_readmissions return raw table.
CREATE TABLE hospital_readmissions_raw (
	age					TEXT,
	time_in_hospital	INTEGER,
	n_lab_procedures	INTEGER,
	n_procedures		INTEGER,
	n_medications		INTEGER,
	n_outpatient		INTEGER,
	n_inpatient			INTEGER,
	n_emergency			INTEGER,
	medical_specialty	TEXT,
	diag_1				TEXT,
	diag_2				TEXT,
	diag_3				TEXT,
	glucose_test		TEXT,
	A1Ctest				TEXT,
	change				TEXT,
	diabetes_med		TEXT,
	readmitted			TEXT
);


-- create hospital raw table.
CREATE TABLE by_hospital_raw (
	provider_id						TEXT,
	hospital_name					TEXT,
	npi								INTEGER,
	address							TEXT,
	city							TEXT, 
	state_abbreviation				TEXT,
	state							TEXT,	
	state_fips_code					TEXT,
	zip_code						TEXT,
	county_name						TEXT,
	county_fips_code				TEXT,
	phone_number					TEXT,
	measure_name					TEXT,
	measure_id						TEXT,
	compared_to_national			TEXT,
	denominator						INTEGER,
	score							NUMERIC,
	lower_estimate					NUMERIC,
	higher_estimate					NUMERIC,
	number_of_patients				INTEGER,
	number_of_patients_returned	INTEGER,
	footnote_code					TEXT,
	footnote_description			TEXT,
	measure_start_date				DATE,
	measure_end_date				DATE,
	icd10_code						TEXT,
	icd10_description				TEXT,
	hcpcs_code						TEXT,
	hcpcs_description				TEXT,
	latitude						NUMERIC,
	longitude						NUMERIC
);


-- loading tracts data.
CREATE TABLE tracts (
	fips			TEXT,
	state			TEXT,
	county			TEXT,
	tract			TEXT,
	popestimate		INTEGER
);