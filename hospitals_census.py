import sys
import pandas as pd

sys.path.append('../python_utils/')

from cohe6590 import Database as db
from cohe6590 import IOFunctions as fnc

def load_hospitals_census(schema, table, engineDetails):
    # Read tracts.csv to dataframe...
    census_tracts = pd.read_csv('../data/tracts.csv', dtype={'fips' : object, 'tract' : object})
    
    # Rename column fips -> fips_tract for joining...
    census_tracts = census_tracts.rename(columns = {'fips' : 'fips_tract'})
    
    # Remove unneeded columns...
    census_tracts = census_tracts.drop(['state', 'county', 'tract'], axis=1)
    
    # Load hospital_clean to dataframe
    hospitals_df = db.executeQuery("SELECT * FROM {0}.{1}".format(schema, table), engineDetails)
    
    # Remove unneeded columns...
    hospitals_df = hospitals_df.drop(['address', 'state_fips_code', 'zip_code','county_fips_code'], axis=1)
    
    # Merge census_tracts dataframe with hospitals_df only those with fips_tract...
    hospitals_df = hospitals_df.merge(census_tracts, on='fips_tract')
    
    # Replace existing hospital_clean table with hospitals_df dataframe...
    db.execute('DROP TABLE IF EXISTS {0}.{1}'.format(schema, table), engineDetails)
    fnc.copyFromDF(schema, table, hospitals_df, engineDetails)


