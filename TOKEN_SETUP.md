# GitHub Token Setup Guide

## 🔐 Secure Token Storage

Your GitHub Personal Access Token is stored in a separate secure file (`.github_token`) that is automatically ignored by git for security.

## 📝 Setup Methods

### Method 1: Using Setup Wizard (Recommended)

Run the setup script:
```bash
python setup.py
```

The wizard will:
- Ask for your GitHub token
- Save it to `.github_token` file automatically
- Configure everything else

### Method 2: Manual Setup

1. **Create the token file:**
   ```bash
   # Copy the example file
   cp github_token.example .github_token
   ```

2. **Edit `.github_token`:**
   - Open `.github_token` in a text editor
   - Paste your GitHub token (remove comments)
   - Save the file

   Example content:
   ```
   ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

### Method 3: Environment Variable

You can also set the token as an environment variable:

**Windows (PowerShell):**
```powershell
$env:GITHUB_TOKEN = "ghp_your_token_here"
```

**Windows (CMD):**
```cmd
set GITHUB_TOKEN=ghp_your_token_here
```

**Linux/Mac:**
```bash
export GITHUB_TOKEN="ghp_your_token_here"
```

## 🔑 Getting Your GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. Give it a name (e.g., "Project Agent")
4. Select the **`repo`** scope (full control of private repositories)
5. Click **"Generate token"**
6. **Copy the token immediately** (you won't see it again!)
7. Paste it in `.github_token` file

## ✅ Verify Token File

Your `.github_token` file should:
- ✅ Contain only your token (or token with comments starting with #)
- ✅ Start with `ghp_` (for GitHub tokens)
- ✅ Be in the same directory as `project_agent.py`
- ✅ Be listed in `.gitignore` (already done)

## 🔒 Security Notes

- ✅ `.github_token` is already in `.gitignore` - it won't be committed to git
- ✅ Never share your token publicly
- ✅ Never commit the token file to version control
- ✅ If your token is compromised, revoke it immediately on GitHub
- ✅ Tokens can be regenerated anytime from GitHub settings

## 🧪 Test Your Token

After setting up, test with:
```bash
python project_agent.py --dry-run
```

If you see "GitHub token not found" error, check:
1. Token file exists and is named `.github_token`
2. Token is on a line without `#` at the start
3. Token starts with `ghp_`
4. No extra spaces or newlines around the token

## 📁 File Locations

- **Token file:** `.github_token` (in project root)
- **Example file:** `github_token.example` (safe to commit)
- **Config file:** `config.json` (no token stored here)

## 🔄 Updating Your Token

If you need to update your token:

1. Edit `.github_token` file
2. Replace the old token with the new one
3. Save the file
4. Run the agent again

Or regenerate via setup:
```bash
python setup.py
```

