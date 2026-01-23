# Reflex Desktop App Template

A comprehensive template demonstrating how to package Reflex web applications into native desktop executables using PyInstaller and PyWebView.

This project serves as a reference implementation for developers looking to distribute their Reflex apps as standalone desktop applications across Windows, macOS, and Linux.


<div align="center">

[![License](https://img.shields.io/github/license/sandyowlet/reflex-desktop-app)](https://github.com/sandyowlet/reflex-desktop-app/blob/main/LICENSE)
[![Commit activity](https://img.shields.io/github/commit-activity/m/sandyowlet/reflex-desktop-app)](https://github.com/sandyowlet/reflex-desktop-app/commits/main)
[![python versions](https://img.shields.io/badge/python-%3E%3D3.13-blue)](https://github.com/sandyowlet/reflex-desktop-app)
</div>

<div align="center">
    <a href="https://github.com/sandyowlet/reflex-desktop-app">Github</a>
</div>

If you enjoy this project, please consider giving a star ⭐️ to support the project!

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python** - The core runtime environment
- **uv** - Modern Python package manager for fast dependency management
- **Git** - Version control system
- **Node.js** (optional) - Required for frontend development and building

## About This Template

This repository provides a complete example of how to:

- Build web applications with the [Reflex](https://reflex.dev) framework
- Use [PyWebView](https://pywebview.flowrl.com/) to embed web content in native desktop windows
- Package them as standalone desktop executables using PyInstaller
- Create cross-platform desktop apps that run without requiring users to install Python

**Key Technologies:**
- **[Reflex](https://reflex.dev)**: A full-stack Python web framework for building interactive web applications
- **[PyWebView](https://pywebview.flowrl.com/)**: A lightweight cross-platform wrapper around WebKit/WebView for displaying HTML content in desktop applications
- **[PyInstaller](https://www.pyinstaller.org/)**: Converts Python applications into standalone executables

Use this template as a starting point for your own Reflex desktop applications by modifying the source code in the `app/` directory.

- Current reflex version: 0.8.25
- Current pyinstaller version: 6.18.0
- Current pywebview version: 6.1

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/sandyowlet/reflex-desktop-app.git
cd reflex-desktop-app
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Install Just (Optional)

For convenience, you can install [just](https://github.com/casey/just) - a command runner that simplifies build operations.

### Development

Start the development server with hot-reload:

```bash
uv run reflex run
```

You can develop and preview your app in the browser following the official Reflex tutorial, enjoying the hot-reload functionality for rapid development.

### Building Your Desktop App

Follow these steps to package your Reflex application into a standalone desktop executable.

#### 1. Configure Environment Variables

Set your production environment variables in `.env.prod` (adjust these for your specific application):

```bash
# Backend server configuration
REFLEX_BACKEND_HOST=127.0.0.1
REFLEX_BACKEND_PORT=23333
REFLEX_FRONTEND_PORT=3000

# Environment mode (DEV or PROD)
REFLEX_ENV_MODE=PROD

# API endpoint URL (must match REFLEX_BACKEND_HOST and REFLEX_BACKEND_PORT)
REFLEX_API_URL=http://127.0.0.1:23333

# Enable debug mode for development
PYWEBVIEW_DEBUG=false
```

#### 2. Customize App and Build Settings

- **`build.spec`**: PyInstaller configuration file - customize bundle name, app icon, and build settings
- **`app/run_prod.py`**: Main application entry point - adjust app window settings and behavior
- **`rxconfig.py`**: Reflex framework configuration - refer to [Reflex documentation](https://reflex.dev/docs) for details

#### 3. Build the Frontend

Package your web application into static files for desktop distribution:

```bash
just build-frontend
```

**Manual build (if not using just):**

```bash
# Set your backend configuration
backend_host=127.0.0.1
backend_port=23333

# Export frontend with production settings
API_URL="http://$backend_host:$backend_port" uv run reflex export --zip-dest-dir="dist" --frontend-only --env=prod --no-ssr

# Prepare static files directory
rm -rf ./static
unzip dist/frontend.zip -d ./static
```

**Test the built application:**

```bash
uv run app/run_prod.py
```

This launches the desktop app with the packaged frontend. After testing, you can proceed with the packaging and build process.

#### 4. Build the Desktop Application

Create a standalone executable bundle using PyInstaller:

```bash
just build-backend
```

**Manual build (if not using just):**

```bash
uv run pyinstaller build.spec -y --distpath=dist/app --workpath=dist/app/.build
```

The compiled application bundle will be available in the `dist/app` folder, ready for distribution.

## PyWebView Integration

This template enables desktop-specific features like native file dialogs, window controls, and system interactions through PyWebView integration.

### Available APIs

The backend provides three APIs that can be called from JavaScript:

- **`callWindowMethod(method, params)`** - Call any PyWebView window method
- **`getWindowAttribute(name)`** - Get window attributes
- **`setWindowAttribute(name, value)`** - Set window attributes

### Usage in Reflex

Use `rx.script` to define JavaScript functions and `rx.call_script` to call them:

```javascript
// Define JavaScript function
const openFileDialog = `
function openFileDialog() {
    return window.pywebview.api.callWindowMethod("create_file_dialog");
}
`;

// Use in component
rx.script(openFileDialog),
rx.button(
    "Open File",
    on_click=rx.call_script("openFileDialog()", callback=State.handle_result)
)
```

This template provides a example of how to open a file dialog using PyWebView and get the selected file path, please refer to `app/main.py` for more details.

## Notes

**Important notes for building and running:**

1. **Module Import Issues**: If you encounter "Module not found" errors during runtime, add the corresponding modules to the `hidden_imports` list in `build.spec`. Since some Reflex components use lazy loading, PyInstaller cannot automatically detect them and they need to be added manually.

2. **Build Mode**: Currently only tested in folder mode, not in single-file mode.

3. **Contents Directory**: Due to Reflex's internal runtime details, in folder mode, you must configure `contents_directory = "."` otherwise the runtime checks will fail.

4. **Bundle Size**: A minimal demo typically packages to around 50MB. Reflex introduces many unnecessary libraries, so if you need to reduce the size, manually exclude unnecessary packages.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

For support, questions, or contributions:

- **Email**: sandyowlet@gmail.com
- **GitHub**: [Create an issue](https://github.com/sandyowlet/reflex-desktop-app/issues)
