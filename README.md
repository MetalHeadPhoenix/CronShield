# CronShield

CronShield is a Python-based cron job scheduler with a web interface. It allows you to schedule and manage bash scripts to run at specified intervals, with logging and monitoring capabilities.

## Features

- **Web Interface**: View scheduled jobs and their execution history via a simple web UI.
- **Flexible Scheduling**: Use APScheduler for cron-like scheduling with various triggers (interval, cron, date).
- **Script Execution**: Run bash scripts from a dedicated scripts directory.
- **Database Logging**: Track job executions with start/end times and status using SQLAlchemy.
- **Configuration**: Easy job configuration via YAML files.
- **Docker Support**: Containerized deployment with Docker.

## Installation

### Prerequisites

- Python 3.12 or higher
- Poetry (for dependency management)

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd CronShield
   ```

2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

3. Activate the virtual environment:
   ```bash
   poetry shell
   ```

## Configuration

Jobs are configured in `config.yaml`. Each job specifies the script to run, trigger type, and parameters. 
You can rename example.config.yaml and fill fields according to sample file.

Example `config.yaml`:
```yaml
jobs:
  - id: nginx_backup
    func: tasks:run_script
    trigger: interval
    seconds: 3600  # Run every hour
    kwargs:
      job_id: nginx_backup
      script_name: "backup.sh"
```

- `id`: Unique identifier for the job
- `func`: Function to execute (must be `tasks:run_script`)
- `trigger`: Scheduling trigger (interval, cron, date)
- `kwargs`: Arguments passed to the function, including `script_name`

## Usage

### Running the Application

1. Ensure your scripts are in the `scripts/` directory.

2. Start the application:
   ```bash
   uvicorn main:app --reload
   ```
3. Open your browser to `http://localhost:8000` to view the web interface.

### Adding Scripts

Place your bash scripts in the `scripts/` directory. Ensure they are executable:
```bash
chmod +x scripts/your_script.sh
```

### Database

The application uses SQLite by default (configured in `database.py`). Job runs are logged automatically.



## API Endpoints

- `GET /`: Web interface displaying current jobs

## Development

### Project Structure

- `main.py`: FastAPI application entry point
- `scheduler.py`: APScheduler setup and job loading
- `tasks.py`: Script execution logic
- `models.py`: SQLAlchemy database models
- `database.py`: Database configuration
- `config.yaml`: Job configuration
- `templates/`: Jinja2 HTML templates
- `scripts/`: Bash scripts to be executed
