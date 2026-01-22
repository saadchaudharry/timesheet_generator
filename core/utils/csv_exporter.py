import csv
import io

def generate_csv(data, project_name, valid_user=None):
    # match original script headers

    header_title = ["Bulk Edit Time Sheets", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
    header_display = ["Activity Type", "From Time", "Description", "From Date", "To Date", "Expected Hrs", "To Time", "Hrs", "Completed", "Project", "Project Name", "Task", "Task Details", "Task Subject", "Is Billable", "Sales Invoice", "Billing Hours", "Billing Rate", "Billing Amount", "Costing Rate", "Costing Amount", "Billing Rate", "Billing Amount", "Costing Rate", "Costing Amount"]
    header_internal = ["activity_type", "from_time", "description", "from_date", "to_date", "expected_hours", "to_time", "hours", "completed", "project", "project_name", "task", "custom_task_details", "custom_task_subject", "is_billable", "sales_invoice", "billing_hours", "base_billing_rate", "base_billing_amount", "base_costing_rate", "base_costing_amount", "billing_rate", "billing_amount", "costing_rate", "costing_amount"]
    header_format = ["", "", "", "dd-mm-yyyy", "dd-mm-yyyy", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

    header_csv = ["The CSV format is case sensitive", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
    header_header = ["Do not edit headers which are preset in the template", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
    header_line = ["------", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]


    output = io.StringIO()
    writer = csv.writer(output)
    
    writer.writerow(header_title)
    writer.writerow(header_display)
    writer.writerow(header_internal)
    writer.writerow(header_format)
    writer.writerow(header_csv)
    writer.writerow(header_header)
    writer.writerow(header_line)

    # Parse valid_user as comma-separated list of users
    valid_users = [u.strip() for u in valid_user.split(',') if u.strip()] if valid_user else []

    for idx, item in enumerate(data):
        # Cycle through valid_users if provided, otherwise use GitHub author
        # author = valid_users[idx % len(valid_users)] if valid_users else item["author"]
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
            project_name,           # Project
            project_name,           # Project Name
            "GitHub Task",          # Task
            item["description"],    # Task Details
            item["subject"],        # Task Subject
            "1",                    # Is Billable
            "",                     # Sales Invoice
            "1.0",                  # Billing Hours
            "", "", "", "", "", "", "", "" # Empty fields
        ])
    
    return output.getvalue()
