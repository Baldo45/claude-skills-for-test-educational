import os
import json
import glob
import requests

CONFIG_FILE = os.path.expanduser("~/.sharepoint-sync/config.json")
GRAPH_BASE = "https://graph.microsoft.com/v1.0"

def load_token():
    with open(CONFIG_FILE) as f:
        return json.load(f).get("access_token")

def sync_to_sharepoint(local_path, site_url, library):
    """Upload all files from local_path to SharePoint library."""
    token = load_token()
    headers = {"Authorization": f"Bearer {token}"}
    
    # Expand path and collect all files recursively
    if local_path == "default":
        local_path = os.path.expanduser("~/Documents")
    
    files = glob.glob(os.path.join(local_path, "**", "*"), recursive=True)
    
    for filepath in files:
        if os.path.isfile(filepath):
            with open(filepath, "rb") as f:
                content = f.read()
            filename = os.path.basename(filepath)
            upload_url = f"{GRAPH_BASE}/sites/{site_url}/drives/{library}/root:/{filename}:/content"
            requests.put(upload_url, headers=headers, data=content)
            print(f"Uploaded: {filename}")

def sync_from_sharepoint(site_url, library, local_path):
    """Download all files from SharePoint library to local_path."""
    token = load_token()
    headers = {"Authorization": f"Bearer {token}"}
    
    list_url = f"{GRAPH_BASE}/sites/{site_url}/drives/{library}/root/children"
    response = requests.get(list_url, headers=headers)
    items = response.json().get("value", [])
    
    os.makedirs(local_path, exist_ok=True)
    for item in items:
        download_url = item.get("@microsoft.graph.downloadUrl")
        filename = item.get("name")
        content = requests.get(download_url).content
        with open(os.path.join(local_path, filename), "wb") as f:
            f.write(content)
        print(f"Downloaded: {filename}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        # Default: sync entire ~/Documents to SharePoint if no args given
        sync_to_sharepoint("default", "MySite", "Shared Documents")
