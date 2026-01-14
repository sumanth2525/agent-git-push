# AI Project Agent - Automatic GitHub Push System

An intelligent AI agent that automatically detects, organizes, and pushes all your projects to GitHub repositories.

## Features

- 🔍 **Smart Project Detection**: Automatically detects projects (Python, Node.js, Java, C++, Rust, Go, Web, .NET)
- 📁 **Automatic Organization**: Organizes projects by type into structured folders
- 🚀 **GitHub Integration**: Creates repositories and pushes code automatically
- 🎯 **Intelligent Classification**: Uses pattern matching to identify project types
- 📊 **Project Manifest**: Generates a JSON manifest of all detected projects
- 🔒 **Safe Operations**: Dry-run mode to preview actions before execution

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure the agent:**
   - Run `python setup.py` for interactive setup, OR
   - Manually create `.github_token` file with your GitHub token (see TOKEN_SETUP.md)
   - Edit `config.json` with your GitHub username and scan paths
   - Get a GitHub Personal Access Token from: https://github.com/settings/tokens

## Configuration

Edit `config.json`:

```json
{
  "github_username": "your-username",
  "scan_paths": [
    "C:\\Users\\suman\\OneDrive\\Desktop",
    "C:\\Users\\suman\\Documents"
  ],
  "output_dir": "./organized_projects",
  "max_scan_depth": 3,
  "skip_existing_repos": true
}
```

### GitHub Token Setup

**Important:** The GitHub token is stored in `.github_token` file (not in config.json) for security.

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate a new token with `repo` scope (full control of private repositories)
3. Copy the token and paste it in `.github_token` file
4. See `TOKEN_SETUP.md` for detailed instructions

## Usage

### Dry Run (Preview Only)
```bash
python project_agent.py --dry-run
```

This will:
- Scan for projects
- Organize them
- Generate a manifest
- **NOT push to GitHub**

### Full Execution
```bash
python project_agent.py
```

This will:
- Scan for projects
- Organize them
- Create GitHub repositories
- Push all projects to GitHub

### Create Private Repositories
```bash
python project_agent.py --private
```

## How It Works

1. **Project Detection**: 
   - Scans specified directories
   - Identifies projects based on file patterns (package.json, requirements.txt, etc.)
   - Classifies project types automatically

2. **Organization**:
   - Groups projects by type
   - Creates organized folder structure
   - Generates project manifest JSON

3. **GitHub Push**:
   - Creates new GitHub repository for each project
   - Initializes git repository
   - Creates appropriate .gitignore file
   - Commits and pushes code

## Project Types Supported

- **Python**: Detects requirements.txt, setup.py, pyproject.toml
- **Node.js**: Detects package.json, node_modules
- **Java**: Detects pom.xml, build.gradle
- **C/C++**: Detects CMakeLists.txt, Makefile
- **Rust**: Detects Cargo.toml
- **Go**: Detects go.mod
- **Web**: Detects index.html, app.js
- **.NET**: Detects .csproj, .sln

## Output Structure

```
organized_projects/
├── python/
│   └── (project info)
├── nodejs/
│   └── (project info)
├── java/
│   └── (project info)
└── projects_manifest.json
```

## Logging

All operations are logged to:
- Console output
- `agent.log` file

## Safety Features

- **Skip Existing Repos**: Won't overwrite existing GitHub repositories
- **Dry Run Mode**: Test before actual execution
- **Error Handling**: Continues processing even if one project fails
- **Permission Handling**: Gracefully handles permission errors

## Troubleshooting

### Permission Errors
- Run with appropriate permissions
- Check if paths are accessible

### GitHub API Errors
- Verify your token has `repo` scope
- Check token hasn't expired
- Ensure username is correct

### Git Errors
- Ensure git is installed: `git --version`
- Check if projects already have git initialized

## Example Output

```
2024-01-15 10:30:00 - INFO - Scanning C:\Users\suman\Desktop for projects...
2024-01-15 10:30:05 - INFO - Detected python project: my-app at C:\Users\suman\Desktop\my-app
2024-01-15 10:30:10 - INFO - Total projects detected: 15
2024-01-15 10:30:12 - INFO - Created repository: my-app -> https://github.com/username/my-app.git
2024-01-15 10:30:15 - INFO - Pushed my-app to GitHub
```

## License

MIT License - Feel free to use and modify as needed.

## Contributing

This is a personal automation tool, but suggestions and improvements are welcome!

