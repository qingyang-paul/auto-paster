# MacOS Auto-Paster

A high-performance, stable automation tool for MacOS that handles repetitive pasting tasks using native AppleScript integration.

## 🚀 Why this tool?

Most automation libraries (like `pyautogui`) simulate individual keystrokes, which can be "interrupted" or lose focus, leading to corrupted data entry. 

This tool leverages **`osascript` (System Events)** to trigger paste events. This method is:
* **More Stable:** Commands are handled at the OS level.
* **Atomic:** The paste operation is treated as a single event, reducing errors during fast repetitions.
* **Efficient:** Optimized for speed without sacrificing MacOS UI compatibility.

## 🛠 Prerequisites

* **OS:** macOS
* **Environment:** [uv](https://github.com/astral-sh/uv) (recommended Python package manager)

## 📦 Installation & Usage

1. **Run the application:**
   ```bash
   uv run paste.py
   ```

2. **Operating the Tool:**
   * **Copy:** Copy your desired text/data to the clipboard.
   * **Initialize:** Click the **Start** button in the tool's UI.
   * **Target:** Click on the destination cell or text field.
   * **Automate:** The tool will automatically begin pasting the content rapidly and repeatedly.

## ⚠️ Accessibility Note
Since this tool uses `System Events`, you may need to grant **Accessibility** permissions to your terminal or Python IDE under:
`System Settings > Privacy & Security > Accessibility`
`System Settings → Privacy & Security → Input Monitoring`