# %% Reverse geocode: 1
import requests
import sys
import time
import shutil

sys.path.append('../python_utils/')

from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry
from cohe6590 import Database as db

# Returns the census tract for the given lat/lon using the FCC's geocode API
def reverseGeocode(lat, lon):
    # return None if lat or lon are None
    if lat is None or lon is None:
        return None

    url = 'https://geo.fcc.gov/api/census/block/find?latitude={}&longitude={}&format=json'.format(lat, lon)

    try:
        s = requests.Session()
        retries = Retry(total=100, backoff_factor=0, status_forcelist=[502])
        s.mount('http://', HTTPAdapter(max_retries=retries))
        s.mount('https://', HTTPAdapter(max_retries=retries))
        json_response = s.get(url).json()
        tract = ''
        try:
            tract = json_response['Block']['FIPS'][:11]
        except (KeyError, TypeError) as ex:
            print('\nERROR:', ex)
    except requests.exceptions.RequestException as ex:
        print('\nERROR:', ex)

    return tract

def reverseTableGeocode(schema, table_hospitals, engineDetails):
    # Add the new column to the table
    db.execute("ALTER TABLE {0}.{1} ADD COLUMN IF NOT EXISTS fips_tract TEXT;".format(schema, table_hospitals),
               engineDetails)

    # Query the table to be reverse geocoded
    need_to_geocode_query = """
    SELECT provider_id, latitude, longitude
    FROM {0}.{1}
    GROUP BY 1, 2, 3
    """.format(schema, table_hospitals)
    df = db.executeQuery(need_to_geocode_query, engineDetails)

    total_rows = len(df)
    print(f"Total rows to reverse geocode: {total_rows}")

    rows_processed = 0
    start_time = time.time()

    # Get terminal width... that's to avoid repeated newlines with help from AI
    terminal_width = shutil.get_terminal_size().columns
    fixed_text_length = len("Reverse geocoding progress: ") + len("| | 100.0%  Est. time: 99m 59s")
    bar_length = max(10, terminal_width - fixed_text_length - 1)

    # Reverse geocode each row and update the database
    for index, row in df.iterrows():
        try:
            tract = reverseGeocode(row.latitude, row.longitude)
            if tract:
                update_tract_query = """
                UPDATE {0}.{1} SET fips_tract = '{2}'
                WHERE provider_id = '{3}';
                """.format(schema, table_hospitals, tract, row.provider_id)
                db.execute(update_tract_query, engineDetails)

            # Increment row count and calculate progress
            rows_processed += 1
            progress = rows_processed / total_rows
            block = int(round(bar_length * progress))
            bar_text = "|{0}{1}| {2:.1f}%".format("#" * block, " " * (bar_length - block), progress * 100)

            # Calculate estimated time
            elapsed_time = time.time() - start_time
            estimated_time_text = ""
            if rows_processed > 0:
                avg_time_per_row = elapsed_time / rows_processed
                time_remaining = avg_time_per_row * (total_rows - rows_processed)
                minutes_remaining = int(time_remaining / 60)
                seconds_remaining = int(time_remaining % 60)
                estimated_time_text = f"  Est. time: {minutes_remaining}m {seconds_remaining}s"

            # Combine the texts and print on a single line
            text = f"\rReverse geocoding progress: {bar_text}{estimated_time_text}"
            sys.stdout.write(text)
            sys.stdout.flush()

        except Exception as e:
            print(f"\nError reverse geocoding provider_id {row.provider_id}: {e}", file=sys.stderr)