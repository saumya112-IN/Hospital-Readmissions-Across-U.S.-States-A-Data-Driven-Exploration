# Imports
from cohe6590 import IOFunctions as fnc

# Tables
table_hospital = 'by_hospital_raw'
table_hospital_readmissions = 'hospital_readmissions_raw'
table_tracts = 'tracts'

def load(file_hospital, file_hospital_readmissions, file_tracts, schema, engineDetails):

    fnc.copyFromCSV(schema, table_hospital, file_hospital, engineDetails)

    fnc.copyFromCSV(schema, table_hospital_readmissions, file_hospital_readmissions, engineDetails)

    fnc.copyFromCSV(schema, table_tracts, file_tracts, engineDetails)