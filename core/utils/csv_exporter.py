import csv
import io

def generate_csv(data, repo_name):
    # match original script headers
    header_display = ["Activity Type", "From Time", "Description", "From Date", "To Date", "Expected Hrs", "To Time", "Hrs", "Completed", "Project", "Project Name", "Task", "Task Details", "Task Subject", "Is Billable", "Sales Invoice", "Billing Hours", "Billing Rate", "Billing Amount", "Costing Rate", "Costing Amount", "Billing Rate", "Billing Amount", "Costing Rate", "Costing Amount"]
    header_internal = ["activity_type", "from_time", "description", "from_date", "to_date", "expected_hours", "to_time", "hours", "completed", "project", "project_name", "task", "custom_task_details", "custom_task_subject", "is_billable", "sales_invoice", "billing_hours", "base_billing_rate", "base_billing_amount", "base_costing_rate", "base_costing_amount", "billing_rate", "billing_amount", "costing_rate", "costing_amount"]
    header_format = ["", "", "", "dd-mm-yyyy", "dd-mm-yyyy", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

    output = io.StringIO()
    writer = csv.writer(output)
    
    writer.writerow(header_display)
    writer.writerow(header_internal)
    writer.writerow(header_format)

    for item in data:
        writer.writerow([
            item["activity_type"],  # Activity Type
            item["from_time"],      # From Time
            item["description"],    # Description
            item["date"],           # From Date
            item["date"],           # To Date
            "1.0",                  # Expected Hrs
            "",                     # To Time
            "1.0",                  # Hrs
            "1",                    # Completed
            repo_name,              # Project
            repo_name,              # Project Name
            "GitHub Task",          # Task
            item["description"],    # Task Details
            item["subject"],        # Task Subject
            "1",                    # Is Billable
            "",                     # Sales Invoice
            "1.0",                  # Billing Hours
            "", "", "", "", "", "", "", "" # Empty fields
        ])
    
    return output.getvalue()
