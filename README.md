# 🌤️ Airflow Weather ETL Pipeline

<div align="center">

![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-3.1.2-017CEE?style=for-the-badge&logo=apache-airflow&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge)

**A production-ready ETL pipeline that extracts real-time weather data from Open-Meteo API and loads it into PostgreSQL using Apache Airflow**

[📖 Documentation](#-documentation) • [🚀 Quick Start](#-quick-start) • [🎯 Features](#-features) • [📊 Architecture](#-architecture)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Documentation](#-documentation)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

This project demonstrates a **complete ETL (Extract, Transform, Load) pipeline** built with Apache Airflow that:

- 📡 **Extracts** real-time weather data from the Open-Meteo API
- 🔄 **Transforms** the data into a structured format
- 💾 **Loads** the processed data into a PostgreSQL database
- ⏰ **Schedules** automatic daily runs
- 🐳 **Runs** in Docker containers for easy deployment

### 🎯 Why This Project?

- ✅ Learn Apache Airflow with a real-world example
- ✅ Understand ETL pipeline design patterns
- ✅ Practice working with APIs and databases
- ✅ Experience Docker containerization
- ✅ Build portfolio-ready data engineering skills

---

## 🎯 Features

### Core Features
- 🌍 **Real-time Weather Data**: Fetches current weather conditions for any location
- 🔄 **Automated Pipeline**: Runs daily without manual intervention
- 💪 **Error Handling**: Robust error handling and retry logic
- 📊 **Data Quality**: Validates and transforms data before loading
- 🐳 **Containerized**: Fully dockerized for consistent environments
- 📈 **Scalable**: Built with production-ready practices

### Technical Features
- ⚡ **Task Dependencies**: Proper DAG structure with task ordering
- 🔌 **Connection Management**: Secure credential handling with Airflow Connections
- 🪝 **Hooks**: Uses Airflow Hooks for API and database interactions
- 📝 **Comprehensive Logging**: Detailed logs for debugging and monitoring
- 🧪 **Testable**: Includes standalone test scripts
- 📚 **Well-Documented**: Extensive inline comments and guides

---

## 📊 Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Apache Airflow DAG                          │
│                                                                 │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐ │
│  │   EXTRACT    │─────▶│  TRANSFORM   │─────▶│     LOAD     │ │
│  │              │      │              │      │              │ │
│  │ Fetch from   │      │ Process &    │      │  Insert to   │ │
│  │ Open-Meteo   │      │ Validate     │      │  PostgreSQL  │ │
│  │     API      │      │    Data      │      │   Database   │ │
│  └──────────────┘      └──────────────┘      └──────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
   🌐 Open-Meteo           🔄 Python              💾 PostgreSQL
      REST API            Transformations           Database
```

### Data Flow

```
1. EXTRACT Phase
   ├─ Connect to Open-Meteo API
   ├─ Request weather data (lat: 51.5074, lon: -0.1278) for London
   └─ Return JSON response

2. TRANSFORM Phase
   ├─ Parse JSON response
   ├─ Extract current_weather object
   ├─ Create flat dictionary structure
   └─ Validate data types

3. LOAD Phase
   ├─ Connect to PostgreSQL
   ├─ Create table if not exists
   ├─ Insert transformed data
   └─ Commit transaction
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| 🎯 Orchestration | Apache Airflow 3.1.2 | Workflow management and scheduling |
| 🐍 Runtime | Python 3.12 | DAG development and task execution |
| 💾 Database | PostgreSQL 13 | Data storage and persistence |
| 🐳 Containerization | Docker & Docker Compose | Environment consistency |
| 🚀 Development Tool | Astronomer Astro CLI | Local Airflow development |
| 🌐 API | Open-Meteo API | Weather data source |
| 📦 HTTP Provider | airflow-providers-http | API communication |
| 🗄️ Postgres Provider | airflow-providers-postgres | Database operations |

---

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

### Required Software
- ✅ **Docker Desktop** (v20.10+)
  - [Download Docker Desktop](https://www.docker.com/products/docker-desktop)
- ✅ **Astronomer Astro CLI** (v1.20+)
  - [Install Astro CLI](https://docs.astronomer.io/astro/cli/install-cli)
- ✅ **Git** (v2.30+)
  - [Download Git](https://git-scm.com/downloads)

### System Requirements
- 💻 **OS**: Windows 10/11, macOS, or Linux
- 🧠 **RAM**: Minimum 4GB (8GB recommended)
- 💾 **Disk Space**: At least 2GB free space
- 🌐 **Internet**: Required for API calls

### Optional but Recommended
- 🐍 **Python 3.12** (for standalone testing)
- 📝 **VS Code** or any code editor
- 🔍 **pgAdmin** or **DBeaver** (for database inspection)

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/ayushh9999/Airflow-Weather-ETL.git
cd Airflow-Weather-ETL
```

### Step 2: Start Airflow with Astro CLI

```bash
# Start all Airflow containers
astro dev start
```

This will start:
- 🌐 **Airflow Webserver** on `http://localhost:8080`
- 📊 **Airflow Scheduler**
- ⚙️ **DAG Processor**
- 🔔 **Triggerer**
- 💾 **PostgreSQL Database** on port `5500`

### Step 3: Verify Installation

```bash
# Check all containers are running
docker ps
```

You should see 5 containers running with status "Up".

### Step 4: Access Airflow UI

1. Open your browser and go to: **http://localhost:8080**
2. Login with default credentials:
   - **Username**: `admin`
   - **Password**: `admin`

🎉 **Success!** You should see the Airflow dashboard.

---

## ⚙️ Configuration

### Step 1: Configure Airflow Connections

The DAG requires two connections to be set up:

#### 1️⃣ PostgreSQL Connection

1. Go to **Admin** → **Connections**
2. Click **+** (Add new record)
3. Fill in:
   - **Connection Id**: `postgres_default`
   - **Connection Type**: `Postgres`
   - **Host**: `postgres`
   - **Schema**: `postgres`
   - **Login**: `postgres`
   - **Password**: `postgres`
   - **Port**: `5432`
4. Click **Save**

#### 2️⃣ Open-Meteo API Connection

1. Go to **Admin** → **Connections**
2. Click **+** (Add new record)
3. Fill in:
   - **Connection Id**: `open_meteo_api`
   - **Connection Type**: `HTTP`
   - **Host**: `https://api.open-meteo.com`
4. Click **Save**

### Step 2: Customize Location (Optional)

To change the weather location, edit `dags/etlweather.py`:

```python
# Find this section and change latitude/longitude
params = {
    'latitude': 51.5074,   # Change to your latitude
    'longitude': -0.1278,  # Change to your longitude
    'current_weather': 'true'
}
```

Popular locations:
- 🗽 **New York**: `40.7128, -74.0060`
- 🌉 **San Francisco**: `37.7749, -122.4194`
- 🗼 **Tokyo**: `35.6762, 139.6503`
- 🏛️ **Paris**: `48.8566, 2.3522`
- 🕌 **Dubai**: `25.2048, 55.2708`

---

## 📖 Usage

### Running the Pipeline

#### Method 1: Manual Trigger (Recommended for First Run)

1. Open Airflow UI: **http://localhost:8080**
2. Find the DAG: `weather_etl_pipeline`
3. Toggle the DAG **ON** (switch on the left)
4. Click the **▶️ Play** button → **Trigger DAG**
5. Watch the progress in real-time!

#### Method 2: Scheduled Runs

The DAG is configured to run **daily** automatically:
- **Schedule**: `@daily` (runs at midnight UTC)
- **Catchup**: Disabled (won't backfill past runs)

### Monitoring Pipeline Execution

#### View Task Status
- ✅ **Green**: Success
- 🔴 **Red**: Failed
- 🟡 **Yellow**: Running
- ⚪ **Gray**: Not started

#### View Logs
1. Click on a task box
2. Select **Log** from the dropdown
3. View detailed execution logs

#### View Data in Database

Connect to PostgreSQL:
```bash
# Using docker exec
docker exec -it <postgres-container-id> psql -U postgres -d postgres

# Or use pgAdmin/DBeaver with:
# Host: localhost
# Port: 5500
# Database: postgres
# Username: postgres
# Password: postgres
```

Query the data:
```sql
-- View all weather records
SELECT * FROM weather_data ORDER BY id DESC;

-- View latest record
SELECT * FROM weather_data ORDER BY id DESC LIMIT 1;

-- View records from last 7 days
SELECT * FROM weather_data WHERE id > (SELECT MAX(id) - 7 FROM weather_data);
```

### Stopping the Pipeline

```bash
# Stop all containers
astro dev stop

# Stop and remove all data (clean slate)
astro dev kill
```

---

## 📁 Project Structure

```
Airflow-Weather-ETL/
│
├── 📂 dags/                          # Airflow DAG definitions
│   ├── etlweather.py                 # Main ETL pipeline DAG
│   └── exampledag.py                 # Example DAG from Astro
│
├── 📂 include/                       # Utility functions (optional)
│
├── 📂 plugins/                       # Custom Airflow plugins (optional)
│
├── 📂 tests/                         # Unit and integration tests
│   └── dags/
│       └── test_dag_example.py       # DAG validation tests
│
├── 📂 .astro/                        # Astro CLI configuration
│   └── config.yaml                   # Project settings (port configs)
│
├── 📄 README.md                      # This file
├── 📄 Dockerfile                     # Airflow Docker image definition
├── 📄 docker-compose.yml             # Multi-container setup (standalone)
├── 📄 requirements.txt               # Python dependencies
├── 📄 packages.txt                   # System-level packages
├── 📄 airflow_settings.yaml          # Airflow configuration
├── 📄 PROJECT_GUIDE.md               # Complete setup guide
├── 📄 QUICK_REFERENCE.md             # Command cheat sheet
├── 📄 CONCEPTS_EXPLAINED.md          # Technical concepts explained
├── 📄 DOCUMENTATION_SUMMARY.md       # Documentation overview
└── 📄 LICENSE                        # Apache 2.0 License

```

### Key Files Explained

| File | Purpose |
|------|---------|
| `dags/etlweather.py` | 🎯 **Main ETL pipeline** - Contains all the extraction, transformation, and loading logic |
| `requirements.txt` | 📦 Lists Python packages (airflow providers, psycopg2, requests) |
| `Dockerfile` | 🐳 Defines the Airflow container image |
| `.astro/config.yaml` | ⚙️ Configures ports and environment settings |
| `airflow_settings.yaml` | 🔧 Airflow-specific configurations |
| `PROJECT_GUIDE.md` | 📖 Comprehensive setup and usage guide |

---

## 📚 Documentation

This project includes extensive documentation to help you learn and understand every aspect:

### 📖 Available Guides

1. **[PROJECT_GUIDE.md](PROJECT_GUIDE.md)** - Complete Project Documentation
   - Detailed architecture explanation
   - Step-by-step setup instructions
   - Code walkthroughs with examples
   - Troubleshooting guide
   - Best practices and tips

2. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Command Cheat Sheet
   - Common Airflow commands
   - Docker commands
   - SQL queries
   - Quick troubleshooting tips
   - Useful URLs and credentials

3. **[CONCEPTS_EXPLAINED.md](CONCEPTS_EXPLAINED.md)** - Technical Concepts
   - What is ETL?
   - What is Apache Airflow?
   - What is a DAG?
   - How APIs work
   - Database fundamentals
   - Docker explained with analogies

4. **[DOCUMENTATION_SUMMARY.md](DOCUMENTATION_SUMMARY.md)** - Documentation Overview
   - Guide to all documentation
   - Learning path recommendations
   - Documentation statistics

### 🎓 Learning Resources

- 📘 [Apache Airflow Official Docs](https://airflow.apache.org/docs/)
- 📙 [Astronomer Guides](https://docs.astronomer.io/)
- 📗 [PostgreSQL Tutorial](https://www.postgresql.org/docs/)
- 📕 [Docker Getting Started](https://docs.docker.com/get-started/)
- 📓 [Open-Meteo API Docs](https://open-meteo.com/en/docs)

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 🔴 Port Already in Use

**Error**: `Bind for 0.0.0.0:5432 failed: port is already allocated`

**Solution**:
```bash
# Check which ports are in use
netstat -ano | findstr :5432

# Kill the process or change port in .astro/config.yaml
```

#### 🔴 DAG Import Errors

**Error**: `ModuleNotFoundError: No module named 'airflow.providers.http'`

**Solution**:
```bash
# Add missing providers to requirements.txt
echo "apache-airflow-providers-http==5.4.0" >> requirements.txt
echo "apache-airflow-providers-postgres==6.4.0" >> requirements.txt

# Restart Airflow
astro dev restart
```

#### 🔴 Connection Not Found

**Error**: `Connection 'open_meteo_api' not found`

**Solution**:
- Go to Airflow UI → Admin → Connections
- Add the required connections (see [Configuration](#️-configuration))

#### 🔴 Docker Not Running

**Error**: `Cannot connect to the Docker daemon`

**Solution**:
- Start Docker Desktop
- Wait for Docker to fully start (check system tray icon)
- Try again

#### 🔴 Database Table Doesn't Exist

**Error**: `relation "weather_data" does not exist`

**Solution**:
- The table is created automatically on first run
- Make sure the `load_weather_data` task completes successfully
- Check PostgreSQL connection settings

### 🆘 Need More Help?

- 📖 Check [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for detailed troubleshooting
- 🔍 Search [Airflow Discussions](https://github.com/apache/airflow/discussions)
- 💬 Ask on [Stack Overflow](https://stackoverflow.com/questions/tagged/airflow)
- 📧 Open an [Issue](https://github.com/ayushh9999/Airflow-Weather-ETL/issues)

---

## 🎨 Customization Ideas

Want to extend this project? Here are some ideas:

### Beginner Level 🌱
- ✨ Change the location to your city
- 🌈 Add more weather parameters (humidity, pressure)
- 📊 Create a simple visualization script
- 📧 Add email notifications on failure

### Intermediate Level 🚀
- 🌍 Fetch weather for multiple cities
- 📈 Add data quality checks
- 🔄 Implement incremental loading
- 📊 Build a Streamlit dashboard
- ⏰ Add hourly forecasts

### Advanced Level 💪
- 🤖 Add machine learning predictions
- 📡 Stream data in real-time
- 🌐 Deploy to AWS/GCP/Azure
- 📊 Integrate with Grafana
- 🔔 Add Slack/Teams notifications
- 🐛 Implement data lineage tracking

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Ways to Contribute
- 🐛 **Report bugs** - Open an issue
- 💡 **Suggest features** - Share your ideas
- 📝 **Improve documentation** - Fix typos, add examples
- 🔧 **Submit pull requests** - Add new features or fixes

### Contribution Steps
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style
- Follow PEP 8 for Python code
- Add comments and docstrings
- Update documentation for new features
- Test your changes before submitting

---

## 📊 Project Statistics

- 📁 **Lines of Code**: ~500
- 📝 **Documentation**: 1,500+ lines
- 🧪 **Test Coverage**: DAG validation included
- 🐳 **Docker Containers**: 5 (Airflow + PostgreSQL)
- 📦 **Dependencies**: 10+ Python packages
- ⭐ **Difficulty**: Beginner to Intermediate

---

## 🏆 Skills You'll Learn

By working with this project, you'll gain experience with:

- ✅ **ETL Design Patterns** - Extract, Transform, Load workflows
- ✅ **Apache Airflow** - DAGs, tasks, operators, hooks
- ✅ **REST APIs** - Making HTTP requests and parsing JSON
- ✅ **SQL & PostgreSQL** - Database operations and queries
- ✅ **Docker** - Containerization and orchestration
- ✅ **Python** - Data processing and automation
- ✅ **Git & GitHub** - Version control and collaboration
- ✅ **Data Engineering** - Pipeline design and best practices

---

## 📝 License

This project is licensed under the **Apache License 2.0** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- 🌟 **Apache Airflow Team** - For the amazing workflow orchestration tool
- 🚀 **Astronomer** - For the Astro CLI development tool
- 🌤️ **Open-Meteo** - For the free weather API
- 💙 **PostgreSQL Community** - For the robust database
- 🐳 **Docker** - For containerization technology
- 📚 **Data Engineering Community** - For inspiration and best practices

---

## 📞 Contact & Support

- 👤 **Author**: Ayush Mondal
- 🐙 **GitHub**: [@ayushh9999](https://github.com/ayushh9999)
- 📧 **Repository**: [https://github.com/ayushh9999/Airflow-Weather-ETL](https://github.com/ayushh9999/Airflow-Weather-ETL)

### Project Links
- 📋 **Issues**: [Report a Bug](https://github.com/ayushh9999/Airflow-Weather-ETL/issues)
- 💬 **Discussions**: [Ask Questions](https://github.com/ayushh9999/Airflow-Weather-ETL/discussions)

---

## 🌟 Star This Repository!

If you found this project helpful, please consider giving it a ⭐ star on GitHub!

It helps others discover the project and motivates me to create more open-source content.

---

## 📈 Project Roadmap

### ✅ Completed
- [x] Basic ETL pipeline implementation
- [x] Docker containerization
- [x] Comprehensive documentation
- [x] Error handling and logging
- [x] Daily scheduling

### 🚧 In Progress
- [ ] Unit tests for all tasks
- [ ] Data quality checks
- [ ] Email notifications

### 🔮 Future Plans
- [ ] Multi-city weather tracking
- [ ] Streamlit dashboard
- [ ] Cloud deployment guide (AWS/GCP/Azure)
- [ ] CI/CD pipeline with GitHub Actions
- [ ] Historical weather data analysis
- [ ] Weather prediction ML model

---

<div align="center">

### 💙 Made with Love for the Data Engineering Community

**Happy Learning! 🚀**

[![GitHub Stars](https://img.shields.io/github/stars/ayushh9999/Airflow-Weather-ETL?style=social)](https://github.com/ayushh9999/Airflow-Weather-ETL/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/ayushh9999/Airflow-Weather-ETL?style=social)](https://github.com/ayushh9999/Airflow-Weather-ETL/network/members)
[![GitHub Issues](https://img.shields.io/github/issues/ayushh9999/Airflow-Weather-ETL)](https://github.com/ayushh9999/Airflow-Weather-ETL/issues)

</div>
