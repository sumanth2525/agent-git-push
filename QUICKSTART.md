# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure the Agent

**Option A: Interactive Setup (Recommended)**
```bash
python setup.py
```

**Option B: Manual Configuration**
1. Create `.github_token` file and add your GitHub Personal Access Token (see TOKEN_SETUP.md)
2. Edit `config.json` and add your GitHub username
3. Add paths to scan for projects in `config.json`

### Step 3: Run the Agent

**Test First (Dry Run):**
```bash
python project_agent.py --dry-run
```

**Push to GitHub:**
```bash
python project_agent.py
```

**Create Private Repositories:**
```bash
python project_agent.py --private
```

## 📋 Windows Users

Double-click `run_agent.bat` or run:
```cmd
run_agent.bat
```

## 📋 Linux/Mac Users

Make executable and run:
```bash
chmod +x run_agent.sh
./run_agent.sh
```

## 🔑 Getting GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select `repo` scope (full control)
4. Copy the token
5. Paste in `.github_token` file (see TOKEN_SETUP.md for details)

## ⚠️ Important Notes

- **Always test with `--dry-run` first!**
- The agent will skip existing repositories
- Projects are organized by type automatically
- All operations are logged to `agent.log`

## 📁 Example Scan Paths

```json
{
  "scan_paths": [
    "C:\\Users\\suman\\OneDrive\\Desktop",
    "C:\\Users\\suman\\Documents",
    "C:\\Users\\suman\\Projects",
    "D:\\MyProjects"
  ]
}
```

## 🎯 What the Agent Does

1. ✅ Scans your specified directories
2. ✅ Detects all projects (Python, Node.js, Java, etc.)
3. ✅ Organizes them by type
4. ✅ Creates GitHub repositories
5. ✅ Pushes code automatically

## 🆘 Troubleshooting

**"No module named 'git'"**
```bash
pip install GitPython
```

**"GitHub API error"**
- Check your token is valid
- Ensure token has `repo` scope
- Verify username is correct

**"Permission denied"**
- Run with appropriate permissions
- Check if paths are accessible

