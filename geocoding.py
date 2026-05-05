# Geocoding function to fill out mmissing lat and lon from datasets...
import sys
import time
import shutil

sys.path.append('../python_utils/')

from cohe6590 import Database as db
from geopy.geocoders import ArcGIS

def geocode_hospitals(schema, table_name, table_census, engine_details): 

    # Create new table like hospitals_clean
    db.execute('''
               CREATE TABLE {0}.{2} (LIKE {0}.{1} INCLUDING ALL);
               
               INSERT INTO {0}.{2}
               SELECT *
               FROM {0}.{1};
               '''.format(schema, table_name, table_census), engine_details)
    
    # Add latitude and longitude columns ti new a table
    db.execute('''
               ALTER TABLE {0}.{1} ADD COLUMN IF NOT EXISTS latitude NUMERIC; 
               ALTER TABLE {0}.{1} ADD COLUMN IF NOT EXISTS longitude NUMERIC;
               '''.format(schema, table_census), engine_details)

    # Query hospitals that need geocoding
    need_to_geocode = """
    SELECT provider_id, address, city, state, zip_code, hospital_name
    FROM {0}.{1}
    GROUP BY 1, 2, 3, 4, 5, 6;
    """.format(schema, table_census)
    df = db.executeQuery(need_to_geocode, engine_details)
    
    #total_hospitals = df.groupby('hospital_name').ngroups
    total_hospitals = len(df)
    print(f"Total hospitals to geocode: {total_hospitals} (including duplicates)")
    
    hospital_count = 0
    start_time = time.time()
    
    # Get terminal width... that's to avoid repeated newlines with help from AI
    terminal_width = shutil.get_terminal_size().columns
    fixed_text_length = len("RGeocoding progress: ") + len("| | 100.0%  Est. time: 99m 59s")
    bar_length = max(10, terminal_width - fixed_text_length - 1)
    
    # Geocode each hospital and update the database
    for idx, row in df.iterrows():
        address = '{} {} {} {}'.format(row.address, row.city, row.state, row.zip_code)
        try:
            location = ArcGIS().geocode(address)
            if location:
                update_lat_lon = """
                UPDATE {0}.{1} SET latitude = {2}, longitude = {3} 
                WHERE provider_id = '{4}';
                """.format(schema, table_census, location.latitude, location.longitude, row.provider_id)
                db.execute(update_lat_lon, engine_details)
            
            # Increment hospital count and calculate progress... I used Google-Fu skills to get this ^_^
            if idx == df.index[0] or df['hospital_name'][idx] != df['hospital_name'][idx - 1]:
                hospital_count += 1
                progress = hospital_count / total_hospitals
                block = int(round(bar_length * progress))
                bar_text = "|{0}{1}| {2:.1f}%".format("#" * block, " " * (bar_length - block), progress * 100)

                # Calculate estimated time
                current_time = time.time()
                elapsed_time = current_time - start_time
                estimated_time_text = ""
                if hospital_count > 0:
                    avg_time_per_hospital = elapsed_time / hospital_count
                    time_remaining = avg_time_per_hospital * (total_hospitals - hospital_count)
                    minutes_remaining = int(time_remaining / 60)
                    seconds_remaining = int(time_remaining % 60)
                    estimated_time_text = f"  Est. time: {minutes_remaining}m {seconds_remaining}s"

                # Combine the texts and print on a single line
                text = f"\rGeocoding progress: {bar_text}{estimated_time_text}"
                sys.stdout.write(text)
                sys.stdout.flush()
            
        except Exception as e:
            print(f"\nError geocoding provider_id {row.provider_id}: {e}")