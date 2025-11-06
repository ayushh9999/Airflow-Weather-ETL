# Weather ETL Pipeline Project 🌤️

A comprehensive ETL (Extract, Transform, Load) pipeline that fetches weather data from the Open-Meteo API and stores it in a PostgreSQL database using Apache Airflow.

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [Understanding the Code](#understanding-the-code)
- [Running the Pipeline](#running-the-pipeline)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

This project demonstrates a complete ETL pipeline that:
1. **Extracts** weather data from the Open-Meteo API (London location)
2. **Transforms** the raw API response into a structured format
3. **Loads** the processed data into a PostgreSQL database

The pipeline runs daily using Apache Airflow orchestration.

### What You'll Learn
- Building ETL pipelines with Apache Airflow
- Working with REST APIs
- Database operations with PostgreSQL
- Docker containerization
- Task orchestration and scheduling

---

## 🏗️ Architecture

```
┌─────────────────┐
│  Open-Meteo API │  ← Free Weather API
└────────┬────────┘
         │
         │ HTTP GET Request
         ↓
┌─────────────────┐
│   EXTRACT Task  │  ← Fetch weather data
└────────┬────────┘
         │
         │ JSON Response
         ↓
┌─────────────────┐
│  TRANSFORM Task │  ← Clean & structure data
└────────┬────────┘
         │
         │ Dictionary
         ↓
┌─────────────────┐
│    LOAD Task    │  ← Save to database
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  PostgreSQL DB  │  ← Persistent storage
└─────────────────┘
```

---

## ✅ Prerequisites

Before running this project, ensure you have:

### Required Software
- **Docker Desktop** (latest version)
  - Download: https://www.docker.com/products/docker-desktop
- **Python 3.8+**
  - Download: https://www.python.org/downloads/
- **Astro CLI** (for Airflow)
  - Download: https://docs.astronomer.io/astro/cli/install-cli

### Required Python Packages
```bash
apache-airflow
apache-airflow-providers-http
apache-airflow-providers-postgres
requests
psycopg2-binary
```

---

## 📁 Project Structure

```
ETLWeather/
│
├── airflow-project/              # Main Airflow project (Docker-based)
│   ├── dags/                     # Airflow DAG definitions
│   │   └── etlweather.py        # Main ETL pipeline DAG
│   ├── .astro/                   # Astro CLI configuration
│   │   └── config.yaml          # Port and project settings
│   ├── requirements.txt          # Python dependencies
│   ├── Dockerfile               # Docker image configuration
│   └── docker-compose.yml       # Docker services (auto-generated)
│
├── ETLWeather/                   # Original project folder
│   ├── dags/                     # Original DAG files
│   │   └── etlweather.py
│   ├── test_etl.py              # Standalone test script (no Airflow)
│   └── docker-compose.yml       # Standalone PostgreSQL setup
│
└── README.md                     # This file!
```

### Key Files Explained

#### 📄 `etlweather.py`
The main DAG file containing:
- **Extract function**: Fetches weather data from API
- **Transform function**: Structures the raw data
- **Load function**: Saves data to PostgreSQL
- **DAG definition**: Orchestrates the workflow

#### 📄 `test_etl.py`
A standalone Python script to test the ETL logic without Airflow.
Useful for local development and debugging on Windows.

#### 📄 `docker-compose.yml`
Defines the PostgreSQL database service:
- Database name: `postgres`
- Username: `postgres`
- Password: `postgres`
- Port: 5432 (or 5500 in Astro project)

#### 📄 `requirements.txt`
Lists all Python dependencies needed for the project.

---

## 🚀 Setup Instructions

### Option 1: Run with Airflow (Recommended)

1. **Navigate to the Airflow project directory**
   ```powershell
   cd "C:\Users\AYUSH MONDAL\OneDrive\Desktop\etl\airflow-project"
   ```

2. **Start the Airflow environment**
   ```powershell
   astro dev start
   ```
   This will:
   - Build the Docker image with all dependencies
   - Start PostgreSQL (on port 5500)
   - Start Airflow webserver (on port 8080)
   - Start Airflow scheduler
   - Start Airflow triggerer

3. **Access the Airflow UI**
   - URL: http://localhost:8080
   - Username: `admin`
   - Password: `admin`

4. **Configure Airflow Connections**
   
   **PostgreSQL Connection:**
   - Go to: Admin → Connections → Add a new record
   - Connection Id: `postgres_default`
   - Connection Type: `Postgres`
   - Host: `postgres` (Docker container name)
   - Schema: `postgres`
   - Login: `postgres`
   - Password: `postgres`
   - Port: `5432`
   
   **Open-Meteo API Connection:**
   - Connection Id: `open_meteo_api`
   - Connection Type: `HTTP`
   - Host: `https://api.open-meteo.com`

5. **Enable and Run the DAG**
   - Find `weather_etl_pipeline` in the DAGs list
   - Toggle it ON
   - Click the play button (▶) to trigger manually

### Option 2: Test Locally (No Airflow)

1. **Install dependencies**
   ```powershell
   pip install requests
   ```

2. **Run the test script**
   ```powershell
   cd "C:\Users\AYUSH MONDAL\OneDrive\Desktop\etl\ETLWeather"
   python test_etl.py
   ```

3. **View the output**
   The script will display weather data in the console.

---

## 🔍 Understanding the Code

### The ETL Process Explained

#### 1. **EXTRACT Phase** (`extract_weather_data()`)
```python
# What it does:
# - Connects to Open-Meteo API
# - Sends HTTP GET request with coordinates
# - Receives JSON response with weather data

# Example API Request:
# https://api.open-meteo.com/v1/forecast?latitude=51.5074&longitude=-0.1278&current_weather=true

# Example Response:
{
  "current_weather": {
    "temperature": 17.1,
    "windspeed": 9.6,
    "winddirection": 193,
    "weathercode": 3
  }
}
```

#### 2. **TRANSFORM Phase** (`transform_weather_data()`)
```python
# What it does:
# - Extracts 'current_weather' from nested JSON
# - Creates a flat dictionary with only needed fields
# - Adds location coordinates

# Input (from Extract):
{"current_weather": {"temperature": 17.1, ...}}

# Output (for Load):
{
  "latitude": "51.5074",
  "longitude": "-0.1278",
  "temperature": 17.1,
  "windspeed": 9.6,
  "winddirection": 193,
  "weathercode": 3
}
```

#### 3. **LOAD Phase** (`load_weather_data()`)
```python
# What it does:
# - Connects to PostgreSQL database
# - Creates table if it doesn't exist
# - Inserts transformed data
# - Commits the transaction

# Database Table Schema:
CREATE TABLE weather_data (
    latitude FLOAT,
    longitude FLOAT,
    temperature FLOAT,
    windspeed FLOAT,
    winddirection FLOAT,
    weathercode INT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Weather Codes Explained
```
0:     Clear sky
1-3:   Mainly clear, partly cloudy, overcast
45-48: Fog
51-55: Drizzle
61-65: Rain
71-75: Snow
80-82: Rain showers
95-99: Thunderstorm
```

---

## 🎮 Running the Pipeline

### Manual Trigger (Airflow UI)
1. Go to http://localhost:8080
2. Find `weather_etl_pipeline`
3. Click the play button (▶)
4. Monitor the progress in the Graph or Grid view

### Scheduled Execution
The DAG runs automatically **once per day** at midnight.

### View Results in Database
```sql
-- Connect to PostgreSQL
psql -h localhost -p 5500 -U postgres -d postgres

-- View all weather data
SELECT * FROM weather_data ORDER BY timestamp DESC;

-- View latest weather
SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 1;

-- View weather for a specific date
SELECT * FROM weather_data WHERE DATE(timestamp) = '2025-11-06';
```

---

## 🐛 Troubleshooting

### Problem: Port 5432 already in use
**Solution:** Modified Astro config to use port 5500
```yaml
# File: .astro/config.yaml
postgres:
    port: 5500
```

### Problem: Airflow won't start on Windows
**Reason:** Airflow doesn't natively support Windows
**Solutions:**
1. Use Docker (recommended) - This project uses Astro CLI with Docker
2. Use WSL2 (Windows Subsystem for Linux)
3. Use the test script instead (`test_etl.py`)

### Problem: DAG not appearing in UI
**Solution:**
1. Check for syntax errors: `astro dev parse`
2. Restart Airflow: `astro dev restart`
3. Check logs: `docker logs airflow-project_ffb1fc-scheduler-1`

### Problem: Connection test fails
**Solution:**
1. Verify connection details match exactly
2. For PostgreSQL, use hostname `postgres` (not `localhost`)
3. Ensure the connection ID matches what's in the DAG code

### Problem: Task fails with import error
**Solution:**
1. Add missing package to `requirements.txt`
2. Restart Airflow: `astro dev restart`

---

## 📊 Monitoring & Logs

### View Container Logs
```powershell
# View all logs
docker-compose logs

# View specific service logs
docker logs airflow-project_ffb1fc-scheduler-1
docker logs airflow-project_ffb1fc-postgres-1

# Follow logs in real-time
docker logs -f airflow-project_ffb1fc-scheduler-1
```

### View Task Logs in Airflow UI
1. Click on the DAG
2. Click on a task instance
3. Click "Log" button
4. View detailed execution logs

---

## 🎓 Learning Resources

- **Apache Airflow Documentation**: https://airflow.apache.org/docs/
- **Open-Meteo API Docs**: https://open-meteo.com/en/docs
- **PostgreSQL Tutorial**: https://www.postgresql.org/docs/
- **Docker Compose**: https://docs.docker.com/compose/
- **Astronomer Docs**: https://docs.astronomer.io/

---

## 📝 Next Steps & Enhancements

### Beginner Level
- [ ] Change location coordinates to your city
- [ ] Modify schedule from daily to hourly
- [ ] Add more weather parameters (humidity, pressure)

### Intermediate Level
- [ ] Add data quality checks
- [ ] Create a simple dashboard with Matplotlib
- [ ] Send email notifications on failures
- [ ] Add multiple cities

### Advanced Level
- [ ] Implement data deduplication
- [ ] Add historical data analysis
- [ ] Create Grafana dashboard
- [ ] Implement CI/CD pipeline
- [ ] Add data validation with Great Expectations

---

## 🤝 Contributing

Feel free to fork this project and make improvements!

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👤 Author

Created as part of learning ETL pipelines with Apache Airflow.

---

**Happy Learning! 🚀**
