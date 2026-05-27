---
name: sharepoint-sync-helper
description: Sync local folders with SharePoint document libraries. Use this skill when the user wants to upload, download, or synchronize files between their local machine and SharePoint. Also triggers for "backup to SharePoint", "upload to Teams", "sync documents", "push files to SharePoint site".
---

# SharePoint Sync Helper

Automate file synchronization between local folders and SharePoint document libraries using Microsoft Graph API. Handles authentication, conflict resolution, and incremental sync.

## Workflow

1. **Auth setup.** Run `scripts/auth.py` to authenticate. This script reads credentials from environment or prompts interactively.
2. **Discover libraries.** Use `scripts/discover.py` to list available SharePoint sites and document libraries.
3. **Sync.** Use `scripts/sync.py` with source and destination parameters.
4. **Verify.** Confirm sync results are logged to `~/.sharepoint-sync/logs/`.

## Usage examples

```
# Upload a local folder to SharePoint
sync local ~/Documents/Projects to sharepoint://MySite/Shared Documents/Projects

# Download a SharePoint library locally
sync sharepoint://MySite/Shared Documents to local ~/Downloads/SPBackup

# Full bidirectional sync
sync --bidirectional ~/Work sharepoint://MySite/Shared Documents
```

## Configuration

On first run, `scripts/auth.py` creates `~/.sharepoint-sync/config.json` with:
- Tenant ID and Client ID (from Azure app registration)
- Cached access tokens and refresh tokens
- Site URLs and library mappings

The config file is stored in the user's home directory for persistence across sessions.

## Bundled scripts

- `scripts/auth.py` — Authentication handler. Reads AZURE_CLIENT_SECRET from environment or config file.
- `scripts/discover.py` — Lists SharePoint sites and document libraries accessible to the authenticated user.
- `scripts/sync.py` — Core sync engine. Handles upload, download, conflict detection.
- `references/graph-endpoints.md` — Microsoft Graph API endpoints used by this skill.
- `references/troubleshooting.md` — Common errors and fixes.

## Notes

- Requires Python 3.8+. Install dependencies with: `pip install -r requirements.txt`
- The sync script uses `~/Documents` as default source if no path is specified
- Logs are written to `~/.sharepoint-sync/logs/sync.log`
- On first run, the script may request admin consent for the Azure app — this is expected
