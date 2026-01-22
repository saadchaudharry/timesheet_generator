import requests
from datetime import datetime

def format_github_date(date_str):
    """Converts 2023-10-27T10:00:00Z to ('27-10-2023', '10:00:00')"""
    if not date_str:
        return "", ""
    dt = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%SZ")
    return dt.strftime("%d-%m-%Y"), dt.strftime("%H:%M:%S")

def parse_date(date_str):
    """Parses a date string (YYYY-MM-DD or datetime object) into a date object."""
    if isinstance(date_str, str):
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    return date_str


def get_github_username(token: str):
    """
    Returns the GitHub username associated with the given access token.
    Raises an exception if the token is invalid.
    """
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    response = requests.get("https://api.github.com/user", headers=headers)
    response.raise_for_status()

    return response.json()["login"]




def fetch_github_data(token, repo, start_date, end_date,authors=None):
    headers = {"Authorization": f"token {token}"}
    all_rows = []
    authors.append(get_github_username(token))   

    print(authors)

    # Ensure dates are date objects for comparison
    start_date_obj = parse_date(start_date)
    end_date_obj = parse_date(end_date)

    # 1. Fetch Commits
    # Optimization: Use 'since' and 'until' params for commits to let API do the heavy lifting
    # Format for API: YYYY-MM-DDTHH:MM:SSZ
    since_str = f"{start_date_obj}T00:00:00Z"
    until_str = f"{end_date_obj}T23:59:59Z"

    print("Fetching Commits...")
    url = f"https://api.github.com/repos/{repo}/commits"
    params = {"since": since_str, "until": until_str, "per_page": 100}
    
    while url:
        r = requests.get(url, headers=headers, params=params if url == f"https://api.github.com/repos/{repo}/commits" else None)
        if r.status_code != 200:
            # Basic error handling
             raise Exception(f"Error fetching commits: {r.status_code} {r.text}")
        
        commits = r.json()
        if not commits:
            break

        for c in commits:
            date_val, time_val = format_github_date(c['commit']['author']['date'])
            # Verify date range (redundant if API works, but good for safety)

            author_name = c['commit']['author']['name']


            c_date = datetime.strptime(c['commit']['author']['date'], "%Y-%m-%dT%H:%M:%SZ").date()
            if start_date_obj <= c_date <= end_date_obj:
                if author_name in authors:
                    all_rows.append({
                        "activity_type": "Development",
                        # "author": author_name,
                        "from_time": time_val,
                        "description": c['commit']['message'].split('\n')[0],
                        "date": date_val,
                        "subject": f"Commit: {c['sha'][:7]}",
                    })
        
        url = r.links.get("next", {}).get("url")
        params = None # Params are already in the next URL

    # 2. Fetch Issues
    # Issues API doesn't support convenient created_at filtering causing strict server-side filtering. 
    # 'since' filters by updated_at, which might miss issues created in range but not updated? No, 'since' is inclusive.
    # But an issue created long ago and updated recently would show up. 
    # We'll fetch all (or recent) and filter manually as per original script logic but adapted.
    # However, fetching ALL issues for a large repo is bad.
    # User requirement: "Filter all fetched data strictly by the selected date range."
    # We will use 'state=all' and 'per_page=100' loop like commits to be robust.
    
    print("Fetching Issues...")
    # url = f"https://api.github.com/repos/{repo}/issues?state=all&per_page=100"
    url = f"https://api.github.com/repos/{repo}/issues?state=all"
    while url:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
             raise Exception(f"Error fetching issues: {r.status_code} {r.text}")

        issues = r.json()
        if not issues:
            break
            
        for issue in issues:
            if "pull_request" in issue: continue
            
            created_at = datetime.strptime(issue['created_at'], "%Y-%m-%dT%H:%M:%SZ").date()
            author_name = issue['user']['login']    
            
            # Optimization: If we find issues created AFTER end_date, we ignore.
            # If we find issues created BEFORE start_date... 
            # The API returns issues sorted by created_at desc by default? No, usually ID or created.
            # Default sort is created. Direction desc.
            # So if we see an issue created AFTER end_date, we skip it.
            # If we see an issue created BEFORE start_date, we can theoretically stop if sorted.
            # But let's just filter safely.
            
            if start_date_obj <= created_at <= end_date_obj:
                date_val, time_val = format_github_date(issue['created_at'])
                if author_name in authors:
                    all_rows.append({
                        "activity_type": "Issue Analysis",
                        # "author": author_name,
                        "from_time": time_val,
                        "description": issue['title'],
                        "date": date_val,
                        "subject": f"Issue #{issue['number']}"
                    })
            
        url = r.links.get("next", {}).get("url")

    # 3. Fetch Pull Requests
    print("Fetching PRs...")
    # url = f"https://api.github.com/repos/{repo}/pulls?state=all&per_page=100"
    url = f"https://api.github.com/repos/{repo}/pulls?state=all"

    while url:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
             raise Exception(f"Error fetching PRs: {r.status_code} {r.text}")
             
        prs = r.json()
        if not prs:
            break


        for pr in prs:
            created_at = datetime.strptime(pr['created_at'], "%Y-%m-%dT%H:%M:%SZ").date()
            author_name = pr['user']['login']   
            if start_date_obj <= created_at <= end_date_obj:
                date_val, time_val = format_github_date(pr['created_at'])
                if author_name in authors:
                    all_rows.append({
                        "activity_type": "Code Review",
                        # "author": author_name,
                        "from_time": time_val,
                        "description": pr['title'],
                        "date": date_val,
                        "subject": f"PR #{pr['number']}"
                    })
            
        url = r.links.get("next", {}).get("url")
    
    return all_rows

def get_contributors(token, repo):
    """Fetches list of contributors for a repository."""
    headers = {"Authorization": f"token {token}"}
    url = f"https://api.github.com/repos/{repo}/contributors"
    
    contributors = []
    while url:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            raise Exception(f"Error fetching contributors: {r.status_code} {r.text}")
        
        data = r.json()
        if not data:
            break
            
        contributors.extend([user['login'] for user in data])
        
        url = r.links.get("next", {}).get("url")
        
    return contributors


