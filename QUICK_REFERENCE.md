# Quick Reference Guide 📚

## 🚀 Common Commands

### Starting & Stopping Airflow
```powershell
# Start Airflow (from airflow-project directory)
astro dev start

# Stop Airflow
astro dev stop

# Restart Airflow (after code changes)
astro dev restart

# Stop and remove all containers
astro dev kill
```

### Viewing Logs
```powershell
# View all container logs
docker-compose logs

# View scheduler logs
docker logs airflow-project_ffb1fc-scheduler-1 -f

# View webserver logs
docker logs airflow-project_ffb1fc-api-server-1 -f

# Check running containers
docker ps
```

### Testing DAG
```powershell
# Parse DAG for syntax errors
astro dev parse

# Run a specific task manually
astro dev run dags test weather_etl_pipeline extract_weather_data 2025-11-06
```

---

## 🔗 Important URLs

- **Airflow UI**: http://localhost:8080
- **PostgreSQL**: localhost:5500
- **API Documentation**: https://open-meteo.com/en/docs

---

## 🔑 Default Credentials

### Airflow UI
- Username: `admin`
- Password: `admin`

### PostgreSQL Database
- Host: `postgres` (from Docker) or `localhost` (from host)
- Port: `5500`
- Database: `postgres`
- Username: `postgres`
- Password: `postgres`

---

## 📂 File Locations

### Key Project Files
```
airflow-project/
├── dags/etlweather.py          ← Your ETL pipeline code
├── requirements.txt            ← Python dependencies
├── .astro/config.yaml          ← Airflow configuration
└── PROJECT_GUIDE.md            ← Full documentation
```

### Where to Make Changes

**Change schedule:**
```python
# In etlweather.py, line ~50
schedule_interval='@daily'  # Change to '@hourly', '@weekly', etc.
```

**Change location:**
```python
# In etlweather.py, line ~20-21
LATITUDE = '51.5074'   # Change to your city's coordinates
LONGITUDE = '-0.1278'
```

**Add Python packages:**
```
# In requirements.txt, add new line:
package-name==version
```

---

## 🔍 Database Queries

### Connect to PostgreSQL
```powershell
# From your machine
docker exec -it airflow-project_ffb1fc-postgres-1 psql -U postgres

# Or using a database tool:
# Host: localhost
# Port: 5500
# Database: postgres
# User: postgres
# Password: postgres
```

### Useful SQL Queries
```sql
-- View all weather data
SELECT * FROM weather_data ORDER BY timestamp DESC;

-- Count total records
SELECT COUNT(*) FROM weather_data;

-- Get latest weather
SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 1;

-- Average temperature over all records
SELECT AVG(temperature) as avg_temp FROM weather_data;

-- Weather data for today
SELECT * FROM weather_data WHERE DATE(timestamp) = CURRENT_DATE;

-- Delete all data (be careful!)
DELETE FROM weather_data;

-- Drop the table (be careful!)
DROP TABLE weather_data;
```

---

## 🐛 Quick Troubleshooting

### Issue: DAG not showing up
```powershell
# Check for syntax errors
astro dev parse

# Restart scheduler
astro dev restart
```

### Issue: Task failing
1. Click on the task in Airflow UI
2. Click "Log" to see error message
3. Fix the error in your code
4. Save the file (Airflow auto-reloads)

### Issue: Connection error
1. Go to Admin → Connections in Airflow UI
2. Verify connection details
3. Test the connection
4. Make sure connection ID matches code

### Issue: Port already in use
```powershell
# Check what's using the port
netstat -ano | findstr :8080

# Kill the process or change port in .astro/config.yaml
```

---

## 📊 Monitoring Your Pipeline

### Check Pipeline Status
- **Green**: Task succeeded ✅
- **Red**: Task failed ❌
- **Yellow**: Task running 🟡
- **Light blue**: Task queued 🔵

### View Task Duration
1. Click on the DAG
2. Go to "Graph" view
3. Hover over tasks to see duration

### Set Up Alerts (Advanced)
```python
# Add to default_args in etlweather.py
'email': ['your-email@example.com'],
'email_on_failure': True,
'email_on_retry': False,
```

---

## 🎯 Testing Checklist

Before running your DAG:
- [ ] Syntax check: `astro dev parse`
- [ ] Connections configured
- [ ] Database accessible
- [ ] API responding
- [ ] No conflicting ports

---

## 📱 Mobile Testing

Want to check your pipeline from another device?

1. Find your computer's IP address:
   ```powershell
   ipconfig
   ```

2. Access from mobile/tablet:
   ```
   http://YOUR-IP-ADDRESS:8080
   ```

---

## 🔄 Update Workflow

When you make changes to code:

1. **DAG Changes** (etlweather.py):
   - Save file
   - Airflow auto-reloads (wait ~30 seconds)
   - Refresh UI

2. **Dependency Changes** (requirements.txt):
   - Save file
   - Run: `astro dev restart`

3. **Configuration Changes** (config.yaml):
   - Save file
   - Run: `astro dev restart`

---

## 🎓 Learning Path

### Week 1: Basics
- [ ] Understand ETL concept
- [ ] Run the existing pipeline
- [ ] View data in database
- [ ] Read all comments in code

### Week 2: Modifications
- [ ] Change location to your city
- [ ] Change schedule to hourly
- [ ] Add a new weather parameter

### Week 3: Advanced
- [ ] Add data quality checks
- [ ] Create error handling
- [ ] Set up email notifications
- [ ] Build a simple dashboard

---

## 💡 Pro Tips

1. **Always check logs first** when something fails
2. **Use the test script** (`test_etl.py`) to debug without Airflow
3. **Version control** your changes with Git
4. **Comment your code** as you make changes
5. **Test in dev before production** (use separate connections)

---

## 🆘 Get Help

If stuck:
1. Check the logs
2. Read error messages carefully
3. Google the error message
4. Check Airflow documentation
5. Ask in Airflow Slack/forums

---

**Keep this guide handy while working on the project! 🚀**
