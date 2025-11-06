# Understanding the Concepts 🧠

This guide explains all the key concepts used in the Weather ETL project in simple terms.

---

## 🎯 What is ETL?

**ETL** stands for **Extract, Transform, Load** - it's a process for moving and processing data.

### Real-World Analogy
Think of ETL like making a smoothie:

1. **Extract** 🍓 - Gather ingredients (strawberries, bananas, milk)
2. **Transform** 🥤 - Blend them together, add ice
3. **Load** 🧊 - Pour into a glass for storage/consumption

### In Our Project
1. **Extract** 🌐 - Get weather data from the internet (API)
2. **Transform** 🔄 - Clean it up and organize it nicely
3. **Load** 💾 - Save it to a database

---

## 🔄 What is Apache Airflow?

**Airflow** is a workflow orchestration tool - it's like a smart assistant that runs your code on a schedule.

### Why Use Airflow?
- ✅ **Scheduling**: Runs your pipeline automatically (daily, hourly, etc.)
- ✅ **Monitoring**: Shows you if tasks succeed or fail
- ✅ **Retry Logic**: Automatically retries failed tasks
- ✅ **Dependencies**: Ensures tasks run in the right order
- ✅ **Logging**: Keeps track of everything that happens

### Real-World Analogy
Airflow is like a calendar app that:
- Reminds you to do tasks
- Shows you what you've completed
- Retries failed tasks automatically
- Makes sure you do things in the right order

---

## 📊 What is a DAG?

**DAG** stands for **Directed Acyclic Graph** - it's a fancy way of saying "a workflow with tasks that run in order."

### Breaking it Down
- **Directed**: Tasks flow in one direction (like a one-way street)
- **Acyclic**: No loops (you don't go back to previous tasks)
- **Graph**: Visual representation of tasks and their connections

### In Our Project
```
Extract → Transform → Load
  📥       🔄         💾
```

### Real-World Analogy
Like a recipe:
1. Wash vegetables (you must do this first)
2. Cut vegetables (you can't skip step 1)
3. Cook vegetables (you can't skip step 2)

You can't cook before cutting, and you can't cut before washing!

---

## 🌐 What is an API?

**API** stands for **Application Programming Interface** - it's a way for programs to talk to each other.

### Real-World Analogy
An API is like a waiter in a restaurant:
- You (your program) tell the waiter (API) what you want
- The waiter goes to the kitchen (server)
- The waiter brings back your food (data)

### In Our Project
```
Your Code → API Request → Open-Meteo Server
    ↑         ↓
    ←  API Response (Weather Data)  ←
```

### HTTP Methods
- **GET**: Ask for data (like reading a menu)
- **POST**: Send data (like placing an order)
- **PUT**: Update data (like changing your order)
- **DELETE**: Remove data (like canceling your order)

We use **GET** because we're just asking for weather data.

---

## 💾 What is PostgreSQL?

**PostgreSQL** (or just "Postgres") is a database - it's like a super organized filing cabinet for your data.

### Why Use a Database?
- ✅ **Organized**: Data is stored in tables (like Excel sheets)
- ✅ **Searchable**: Find data quickly with queries
- ✅ **Persistent**: Data stays even if computer restarts
- ✅ **Structured**: Data has a defined format
- ✅ **Scalable**: Can store millions of records

### In Our Project
We store weather data in a table with columns:
```
┌──────────┬───────────┬─────────────┬───────────┬──────────────┬────────────┬─────────────┐
│ latitude │ longitude │ temperature │ windspeed │ winddirection│ weathercode│ timestamp   │
├──────────┼───────────┼─────────────┼───────────┼──────────────┼────────────┼─────────────┤
│ 51.5074  │ -0.1278   │ 17.1        │ 9.6       │ 193          │ 3          │ 2025-11-06  │
└──────────┴───────────┴─────────────┴───────────┴──────────────┴────────────┴─────────────┘
```

### Real-World Analogy
A database is like a library:
- **Tables** = Different sections (Fiction, Non-fiction)
- **Rows** = Individual books
- **Columns** = Book properties (Title, Author, Year)

---

## 🐳 What is Docker?

**Docker** is a tool that packages your application and all its dependencies into a container.

### Real-World Analogy
Docker is like a shipping container:
- Contains everything your app needs
- Works the same way on any computer
- Easy to move around
- Isolated from other containers

### Why Use Docker?
- ✅ **Consistency**: Works the same everywhere
- ✅ **Isolation**: Doesn't interfere with other programs
- ✅ **Easy Setup**: One command to start everything
- ✅ **Reproducible**: Same environment every time

### In Our Project
We use Docker to run:
- Airflow (workflow tool)
- PostgreSQL (database)
- All Python dependencies

---

## 🔌 What are Connections?

**Connections** in Airflow store login information for external services.

### Why Use Connections?
- ✅ **Security**: Passwords aren't in your code
- ✅ **Reusability**: Use the same connection in multiple DAGs
- ✅ **Flexibility**: Easy to change without editing code
- ✅ **Management**: Centralized place for credentials

### In Our Project
We have two connections:

1. **postgres_default**: How to connect to our database
   ```
   Host: postgres
   Port: 5432
   Username: postgres
   Password: postgres
   Database: postgres
   ```

2. **open_meteo_api**: How to connect to the weather API
   ```
   Host: https://api.open-meteo.com
   ```

### Real-World Analogy
Connections are like saved contact numbers in your phone:
- You don't memorize every phone number
- You just look up the contact name
- Easy to update if someone changes their number

---

## 🔐 What are Hooks?

**Hooks** in Airflow are pre-built tools to interact with external systems.

### Types of Hooks We Use

1. **HttpHook**: Makes API calls
   ```python
   http_hook = HttpHook(http_conn_id='open_meteo_api')
   response = http_hook.run('/v1/forecast?...')
   ```

2. **PostgresHook**: Interacts with PostgreSQL
   ```python
   pg_hook = PostgresHook(postgres_conn_id='postgres_default')
   conn = pg_hook.get_conn()
   ```

### Why Use Hooks?
- ✅ **Simplified**: Less code to write
- ✅ **Built-in Features**: Automatic retries, logging, etc.
- ✅ **Connection Management**: Handles credentials automatically
- ✅ **Best Practices**: Follows Airflow conventions

### Real-World Analogy
Hooks are like power tools:
- You could use a manual saw (write connection code yourself)
- Or use a power saw (use a Hook) - faster and easier!

---

## 📝 What are Tasks?

**Tasks** are individual steps in your workflow.

### In Our Project
```python
@task()
def extract_weather_data():
    # This is a task
    pass
```

### Task Decorators
The `@task()` decorator tells Airflow:
- This function is a task
- It can be scheduled
- It can be monitored
- It can be retried if it fails

### Task Dependencies
```python
# This creates a flow: extract → transform → load
weather_data = extract_weather_data()
transformed_data = transform_weather_data(weather_data)
load_weather_data(transformed_data)
```

---

## 🕐 What are Schedules?

**Schedules** tell Airflow when to run your DAG.

### Schedule Options
```python
'@once'      # Run only once
'@hourly'    # Every hour
'@daily'     # Once per day at midnight
'@weekly'    # Once per week
'@monthly'   # Once per month
'@yearly'    # Once per year

# Custom (using cron syntax):
'0 9 * * *'  # Every day at 9 AM
'*/15 * * * *'  # Every 15 minutes
```

### In Our Project
```python
schedule_interval='@daily'  # Runs once per day
```

---

## 🗂️ What is JSON?

**JSON** (JavaScript Object Notation) is a format for storing and exchanging data.

### Example from Our Project
```json
{
  "current_weather": {
    "temperature": 17.1,
    "windspeed": 9.6,
    "winddirection": 193,
    "weathercode": 3
  }
}
```

### Why Use JSON?
- ✅ **Human-Readable**: Easy to read and understand
- ✅ **Universal**: Works with any programming language
- ✅ **Lightweight**: Small file size
- ✅ **Structured**: Clear organization

### Real-World Analogy
JSON is like a labeled box:
```
Box labeled "current_weather" contains:
├── Label: "temperature" → Value: 17.1
├── Label: "windspeed" → Value: 9.6
├── Label: "winddirection" → Value: 193
└── Label: "weathercode" → Value: 3
```

---

## 📊 Understanding Data Types

### Float
Numbers with decimal points
```python
temperature = 17.1  # Float
```

### Integer (Int)
Whole numbers
```python
weathercode = 3  # Integer
```

### String
Text
```python
latitude = '51.5074'  # String
```

### Dictionary
Key-value pairs (like a real dictionary)
```python
data = {
    'temperature': 17.1,
    'windspeed': 9.6
}
```

---

## 🔄 Understanding the Flow

### Complete Pipeline Flow
```
1. ⏰ Scheduler triggers DAG at midnight

2. 📥 Extract Task starts
   └─ Connects to Open-Meteo API
   └─ Sends request with coordinates
   └─ Receives JSON response
   └─ Returns weather data

3. 🔄 Transform Task starts
   └─ Receives data from Extract
   └─ Extracts needed fields
   └─ Creates clean dictionary
   └─ Returns transformed data

4. 💾 Load Task starts
   └─ Receives data from Transform
   └─ Connects to PostgreSQL
   └─ Creates table (if needed)
   └─ Inserts data
   └─ Commits transaction

5. ✅ DAG completes successfully
```

---

## 🎓 Key Takeaways

1. **ETL**: Extract → Transform → Load (the main process)
2. **Airflow**: Orchestrates and schedules your workflow
3. **DAG**: Your workflow definition (tasks + dependencies)
4. **Tasks**: Individual steps in your workflow
5. **Hooks**: Tools to connect to external systems
6. **Connections**: Stored credentials for external services
7. **API**: Way to get data from the internet
8. **PostgreSQL**: Database to store your data
9. **Docker**: Packages everything to run consistently

---

## 🤔 Common Questions

**Q: Why not just run a Python script?**
A: Airflow adds scheduling, monitoring, retries, and logging automatically.

**Q: Why use a database instead of a file?**
A: Databases are faster, more organized, and can handle large amounts of data.

**Q: Why Docker?**
A: It ensures the project works the same on every computer.

**Q: Why separate Extract, Transform, Load?**
A: Makes code cleaner, easier to debug, and more maintainable.

**Q: Can I change the location?**
A: Yes! Just change LATITUDE and LONGITUDE in the code.

---

**Now you understand how everything works! 🎉**
