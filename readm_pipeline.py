# %% Initialize
# Required imports...
import sys
import time
sys.path.append('../python_utils/')
from cohe6590 import Database as db
from cohe6590 import Properties as prop

sys.path.append('python/')
props = prop.read('config.properties')

# %% Read in properties files and we'll be using postgres privileges, so make usre you know your password...
print('\nEnter your postgres password:\n')
engineDetailsPostgres = db.readProperties(props['postgresProperties'])


# %% Initializing tables in the database...
replace = {'[user]': props['user'], '[schema]': props['schema']}

# Tables initializing...
db.executeFile(props['tables_init_sql'], engineDetailsPostgres, replace=replace)


# %% Importing data to tables...
# Import file loader
import files_load as fl

fl.load(props['file_hospital'], props['file_hospital_readmissions'], props['file_tracts'], props['schema'], engineDetailsPostgres)


# %% Clean hospital raw table...
db.executeFile(props['hospitals_clean_sql'], engineDetailsPostgres, replace=replace)


# %% Geocoding... this could take a while 40-45 min ...
import geocoding as g

start_time = time.time()
print(
    f"\nGeocoding started at: {time.strftime('%I:%M:%S %p', time.localtime(start_time))}\n"
    "This could take a while ~(40-45 min), be patient and get some coffee ...\n"
)

g.geocode_hospitals(props['schema'], props['table_hospitals_clean'], props['table_hospitals_census'], engineDetailsPostgres)
print(f"\nGeocoding completed in {(time.time() - start_time) / 60:.0f} minutes.\n")


# %% Reverse gecoding to merge with census tracts to get popestimates...
import reverse_geocoding as rg

start_time = time.time()
print(
    f"Reverse Geocoding started at: {time.strftime('%I:%M:%S %p', time.localtime(start_time))}\n\n"
    "Internet speed may impact the process ~(10-20 min), so be patient ...\n"
)

rg.reverseTableGeocode(props['schema'], props['table_hospitals_census'], engineDetailsPostgres)
print(f"\nReverse Geocoding completed in {(time.time() - start_time) / 60:.0f} minutes.\n")


# %% Popestimate for hospital_clean table in the database to prepare for Tableau and Python visulizations...
import hospitals_census as hc
hc.load_hospitals_census(props['schema'], props['table_hospitals_census'], engineDetailsPostgres)


# %% Cleaning...
del engineDetailsPostgres, props

