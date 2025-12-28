# GitHub Timesheet Generator

A Django web application to export GitHub activity (Commits, Issues, PRs) into a specific CSV timesheet format.

## Features
- Fetches Commits, Issues, and Pull Requests from GitHub API.
- Filters strictly by date range.
- Exports to a bulk timesheet CSV format matching legacy requirements.
- Secure: GitHub tokens are never stored in the database.

## Prerequisites
- Python 3.8+
- Django 4.2+

## Setup Instructions

1. **Clone the repository** (if applicable) or navigate to the project directory.

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Migrations** (Required for session handling):
   ```bash
   python manage.py migrate
   ```

4. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**:
   Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Usage
1. Enter your **GitHub Personal Access Token**.
2. Enter the **Repository Name** (e.g., `owner/repo`).
3. Select the **From Date** and **To Date**.
4. Click **Generate Timesheet**.
5. Once complete, download the generated CSV file.

## Project Structure
- `core/services/github_client.py`: Handles GitHub API interactions.
- `core/utils/csv_exporter.py`: Logic for formatting the CSV.
- `core/views.py`: Application views (Form, Generate, Success, Download).
- `core/templates/`: Bootstrap 5 templates.
