# Node.js Projects Scanner

A beautiful, Material Design-inspired desktop application for scanning and managing Node.js projects on your local machine. Built with Python and Tkinter, featuring a modern UI with Node.js's signature green color scheme.

![Node.js Projects Scanner](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)

## 📋 Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## ✨ Features

- **🔍 Smart Project Detection**: Automatically scans directories to find Node.js projects by detecting `package.json` file
- **📁 Persistent Storage**: Saves scanned project paths to a file for quick access on next launch
- **✅ Project Validation**: On startup, automatically validates and removes deleted projects from the list
- **📦 node_modules Directory Management**: 
  - Visual indicators showing which projects have `node_modules/` directories
  - Bulk removal of node_modules from selected projects
- **🔗 Quick Actions**:
  - Open projects directly in VSCode with one click
  - Open project folders in file explorer
- **🎨 Material Design UI**: Beautiful, modern interface with Node.js's green color scheme
- **💾 Auto-save**: Remembers the last scanned folder path
- **📊 Project List**: Scrollable list with all your Node.js projects

## 🖼️ Screenshots

The application features a clean, Material Design-inspired interface with:
- Node.js green header bar
- Card-based layout for better organization
- Color-coded node_modules directory indicators
- Compact, efficient use of space

## 🚀 Installation

### Quick Start (Windows)

**Download the ready-to-use executable:**

📥 **[Download NodeJSProjectScanner.exe](https://github.com/abdelhaqelamraoui/nodejs-projects-scanner/releases/latest)** (Windows)

Simply download and run the `.exe` file - no Python installation required!

> **📌 Note:** Linux and macOS versions are coming soon! 🐧🍎

### Development Installation

If you want to run from source or contribute to the project:

#### Prerequisites

- Python 3.6 or higher
- Tkinter (usually included with Python)
- pip (Python package manager)

#### Setup

1. Clone the repository:
```bash
git clone https://github.com/abdelhaqelamraoui/nodejs-projects-scanner.git
cd nodejs-projects-scanner
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

> **Note:** The `requirements.txt` file contains dependencies needed for building the executable with PyInstaller. The application itself uses only Python standard library modules, so you can run it directly with `python main.py` without installing dependencies if you don't plan to build the executable.

3. Run the application:
```bash
python main.py
```

### Building Executable (Windows)

To build your own Windows executable:

1. Make sure you have installed the dependencies:
```bash
pip install -r requirements.txt
```

2. Build the executable using PyInstaller:
```bash
pyinstaller main.py --onefile --windowed --name "NodeJSProjectScanner"
```

The executable will be created in the `dist/` folder as `NodeJSProjectScanner.exe`.

**Build Command Breakdown:**
- `--onefile`: Creates a single executable file
- `--windowed`: Hides the console window (GUI-only mode)
- `--name "NodeJSProjectScanner"`: Sets the output executable name

## 📖 Usage

### Scanning for Projects

1. **Launch the application**: Run `python main.py`
2. **Select a folder**: Click "Browse" to choose the directory you want to scan
3. **Scan**: Click "Scan Projects" to find all Node.js projects in the selected directory
4. **View results**: All found Node.js projects will be displayed in the list

### Managing Projects

- **Open in VSCode**: Click the "VSCode" button next to any project
- **Open folder**: Double-click on a project path to open it in your file explorer
- **Remove node_modules**: 
  - Check the boxes next to projects with node_modules directories
  - Click "Remove node_modules" to delete `node_modules/` folders from selected projects

### Project Persistence

- Projects are automatically saved to `nodejs_projects.txt`
- The last scanned folder is saved to `scanned_folder.txt`
- On startup, the app validates all saved projects and removes any that no longer exist

## 📁 Project Structure

```
nodejs_scanner/
├── main.py              # Application entry point
├── gui.py               # Main GUI application with Material Design styling
├── scanner.py           # Core scanning logic for detecting Node.js projects
├── utils.py             # Utility functions (file operations, VSCode integration)
├── requirements.txt     # Python dependencies for development
├── nodejs_projects.txt  # Stored project paths (auto-generated)
├── scanned_folder.txt   # Last scanned folder path (auto-generated)
└── README.md           # This file
```

## 🔧 How It Works

### Project Detection

The scanner identifies Node.js projects by checking for:
1. Presence of `package.json` file
2. Valid JSON structure with `name`, `dependencies`, or `devDependencies` fields

### File Storage

- **nodejs_projects.txt**: Stores all discovered Node.js project paths with metadata
- **scanned_folder.txt**: Remembers the last directory you scanned for convenience

### node_modules Directory Detection

The app checks each project for the presence of a `node_modules/` directory and displays:
- ✓ (green) if node_modules directory exists
- ✗ (gray) if node_modules directory doesn't exist

## 🤝 Contributing

We welcome contributions! This project is open for improvements and new features. Here's how you can help:

### Ways to Contribute

- 🐛 **Report bugs**: Found an issue? Open an issue on GitHub
- 💡 **Suggest features**: Have an idea? We'd love to hear it!
- 🔧 **Submit pull requests**: Fix bugs or add features
- 📝 **Improve documentation**: Help make the README better
- 🎨 **UI/UX improvements**: Enhance the Material Design interface
- ⚡ **Performance optimizations**: Make the scanner faster
- 🌐 **Multi-language support**: Add translations

### Contribution Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Areas for Improvement

- [ ] Add support for scanning multiple directories
- [ ] Implement project filtering and search
- [ ] Add project statistics (Node.js version, dependencies, etc.)
- [ ] Export project list to different formats (CSV, JSON)
- [ ] Add dark mode support
- [ ] Implement project grouping/folders
- [ ] Add keyboard shortcuts
- [ ] Support for other IDEs (WebStorm, Sublime Text, etc.)
- [ ] Add project health checks
- [ ] Implement batch operations (npm install, yarn install, etc.)

## 👤 Author

**Abdelhaq El Amraoui**

- GitHub: [@abdelhaqelamraoui](https://github.com/abdelhaqelamraoui)
- Project Repository: [nodejs-projects-scanner](https://github.com/abdelhaqelamraoui/nodejs-projects-scanner)

Made with ❤️ by [Abdelhaq El Amraoui](https://github.com/abdelhaqelamraoui/nodejs-projects-scanner)

## 📄 License

This project is open source and available for use, modification, and distribution. Feel free to use it in your projects!

## 🙏 Acknowledgments

- Built with [Node.js](https://nodejs.org) in mind
- UI inspired by [Material Design](https://material.io/design)
- Thanks to all contributors who help improve this project!

---

⭐ If you find this project useful, please consider giving it a star on GitHub!

