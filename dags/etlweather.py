"""
Weather ETL Pipeline DAG
========================
This DAG extracts weather data from the Open-Meteo API, transforms it,
and loads it into a PostgreSQL database.

Schedule: Daily (@daily)
Author: Airflow Team
"""

# ============================================================================
# IMPORTS - Required libraries and modules
# ============================================================================

# Core Airflow imports
from airflow import DAG  # Main DAG class to define workflow
from airflow.providers.http.hooks.http import HttpHook  # For HTTP API calls
from airflow.providers.postgres.hooks.postgres import PostgresHook  # For PostgreSQL operations
from airflow.decorators import task  # Decorator to convert Python functions to Airflow tasks
from airflow.utils.dates import days_ago  # Utility to calculate past dates

# Standard Python libraries
import requests  # HTTP library (used by HttpHook internally)
import json  # For JSON data handling

# ============================================================================
# CONFIGURATION - Constants and settings
# ============================================================================

# Geographic coordinates for London, UK
# These coordinates are used to fetch weather data for a specific location
LATITUDE = '51.5074'   # London's latitude
LONGITUDE = '-0.1278'  # London's longitude

# Airflow Connection IDs (configured in Airflow UI -> Admin -> Connections)
POSTGRES_CONN_ID = 'postgres_default'  # PostgreSQL database connection
API_CONN_ID = 'open_meteo_api'         # Open-Meteo Weather API connection

# ============================================================================
# DAG DEFAULT ARGUMENTS
# ============================================================================

# These arguments apply to all tasks in the DAG unless overridden
default_args = {
    'owner': 'airflow',         # Owner of the DAG (shows in UI)
    'start_date': days_ago(1)   # DAG will start processing from yesterday
}

# ============================================================================
# DAG DEFINITION
# ============================================================================

# Create the DAG (Directed Acyclic Graph) - the workflow container
with DAG(
    dag_id='weather_etl_pipeline',      # Unique identifier for this DAG
    default_args=default_args,           # Apply default arguments to all tasks
    schedule_interval='@daily',          # Run once per day at midnight
    catchup=False                        # Don't run for past dates (only current)
) as dags:
    
    # ========================================================================
    # TASK 1: EXTRACT - Get weather data from API
    # ========================================================================
    
    @task()
    def extract_weather_data():
        """
        Extract weather data from Open-Meteo API using Airflow HTTP Connection.
        
        This task:
        1. Connects to the Open-Meteo API using configured connection
        2. Requests current weather data for the specified coordinates
        3. Returns the JSON response containing weather information
        
        Returns:
            dict: JSON response with weather data including temperature, 
                  wind speed, wind direction, and weather code
        
        Raises:
            Exception: If the API request fails (non-200 status code)
        """

        # Initialize HTTP Hook to make API calls
        # HttpHook manages the connection details stored in Airflow
        http_hook = HttpHook(http_conn_id=API_CONN_ID, method='GET')

        # Build the API endpoint URL with query parameters
        # Example: /v1/forecast?latitude=51.5074&longitude=-0.1278&current_weather=true
        # This requests current weather data for the specified location
        endpoint = f'/v1/forecast?latitude={LATITUDE}&longitude={LONGITUDE}&current_weather=true'

        # Make the HTTP GET request to the API
        # The hook automatically handles the base URL from the connection
        response = http_hook.run(endpoint)

        # Check if the request was successful (HTTP 200 OK)
        if response.status_code == 200:
            # Parse and return the JSON response
            return response.json()
        else:
            # Raise an exception if the request failed
            raise Exception(f"Failed to fetch weather data: {response.status_code}")
        
    # ========================================================================
    # TASK 2: TRANSFORM - Process and structure the data
    # ========================================================================
    
    @task()
    def transform_weather_data(weather_data):
        """
        Transform the extracted weather data into a structured format.
        
        This task:
        1. Extracts the 'current_weather' object from the API response
        2. Creates a clean, flat dictionary with only the needed fields
        3. Adds location coordinates to the transformed data
        
        Args:
            weather_data (dict): Raw JSON response from the API
        
        Returns:
            dict: Transformed data with keys: latitude, longitude, 
                  temperature, windspeed, winddirection, weathercode
        """
        
        # Extract the current weather object from the API response
        # The API returns nested JSON, we only need the 'current_weather' part
        current_weather = weather_data['current_weather']
        
        # Create a clean, structured dictionary with only the fields we need
        # This flattens the data and adds location information
        transformed_data = {
            'latitude': LATITUDE,                              # Location latitude
            'longitude': LONGITUDE,                            # Location longitude
            'temperature': current_weather['temperature'],     # Temperature in Celsius
            'windspeed': current_weather['windspeed'],         # Wind speed in km/h
            'winddirection': current_weather['winddirection'], # Wind direction in degrees
            'weathercode': current_weather['weathercode']      # WMO weather code (0-99)
        }
        
        # Return the transformed data for the next task
        return transformed_data
    
    # ========================================================================
    # TASK 3: LOAD - Store data in PostgreSQL database
    # ========================================================================
    
    @task()
    def load_weather_data(transformed_data):
        """
        Load transformed weather data into PostgreSQL database.
        
        This task:
        1. Connects to PostgreSQL using configured connection
        2. Creates the weather_data table if it doesn't exist
        3. Inserts the transformed weather data into the table
        4. Commits the transaction and closes the connection
        
        Args:
            transformed_data (dict): Transformed weather data from previous task
        
        Table Schema:
            - latitude (FLOAT): Geographic latitude
            - longitude (FLOAT): Geographic longitude
            - temperature (FLOAT): Temperature in Celsius
            - windspeed (FLOAT): Wind speed in km/h
            - winddirection (FLOAT): Wind direction in degrees
            - weathercode (INT): WMO weather interpretation code
            - timestamp (TIMESTAMP): Auto-generated insertion timestamp
        """
        
        # Initialize PostgreSQL Hook to interact with the database
        # PostgresHook manages the connection details stored in Airflow
        pg_hook = PostgresHook(postgres_conn_id=POSTGRES_CONN_ID)
        
        # Get a connection object to the database
        conn = pg_hook.get_conn()
        
        # Create a cursor to execute SQL commands
        cursor = conn.cursor()

        # Create the weather_data table if it doesn't already exist
        # This ensures the table is ready to receive data on first run
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
            latitude FLOAT,                                    -- Location latitude
            longitude FLOAT,                                   -- Location longitude
            temperature FLOAT,                                 -- Temperature (°C)
            windspeed FLOAT,                                   -- Wind speed (km/h)
            winddirection FLOAT,                               -- Wind direction (degrees)
            weathercode INT,                                   -- WMO weather code
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP      -- Auto-generated timestamp
        );
        """)

        # Insert the transformed weather data into the table
        # Using parameterized query (%s) to prevent SQL injection
        cursor.execute("""
        INSERT INTO weather_data (latitude, longitude, temperature, windspeed, winddirection, weathercode)
        VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            transformed_data['latitude'],       # Latitude value
            transformed_data['longitude'],      # Longitude value
            transformed_data['temperature'],    # Temperature value
            transformed_data['windspeed'],      # Wind speed value
            transformed_data['winddirection'],  # Wind direction value
            transformed_data['weathercode']     # Weather code value
        ))

        # Commit the transaction to save changes to the database
        conn.commit()
        
        # Close the cursor to free up resources
        cursor.close()

    # ========================================================================
    # DAG WORKFLOW - Define task dependencies and execution order
    # ========================================================================
    
    # Execute tasks in sequence: Extract → Transform → Load
    # Task outputs are automatically passed to the next task as inputs
    
    # Step 1: Extract weather data from API
    weather_data = extract_weather_data()
    
    # Step 2: Transform the raw data into structured format
    # The weather_data from step 1 is passed as input
    transformed_data = transform_weather_data(weather_data)
    
    # Step 3: Load the transformed data into PostgreSQL
    # The transformed_data from step 2 is passed as input
    load_weather_data(transformed_data)

# ============================================================================
# END OF DAG DEFINITION
# ============================================================================

        
    




    


