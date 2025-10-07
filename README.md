# Shortcut Helper

Shortcut Helper is a Windows desktop companion that turns hard-to-remember key combinations into a friendly, clickable keyboard overlay. Hold or toggle the `Insert` key to summon the interface, browse shortcuts, and execute tasks without leaving your flow.

![Shortcut Helper preview](gui.png)

## Features
- Interactive on-screen keyboard highlights every key with built-in or custom shortcuts.
- Instant search filters by key names, shortcut combinations, or action descriptions (Traditional Chinese and English).
- Detail pages explain each shortcut and let you trigger it directly from the app.
- Custom shortcut editor supports keyboard combos or CMD commands, with built-in overrides and quick execution history.
- Configurable trigger mode (hold/toggle), transparency, language, and theme stored in `config.json`.

## Getting Started
1. Ensure Python 3.9+ is installed on Windows (Tkinter is included by default).
2. Install runtime dependencies:
   ```bash
   pip install pynput pillow
   ```
3. Launch the app:
   ```bash
   python main.py
   ```

## Usage Tips
- **Show/Hide**: Hold `Insert` (hold mode) or tap `Insert` (toggle mode) depending on your configuration.
- **Search**: Start typing to filter shortcuts; hover keys for quick previews and click to open details.
- **Custom Shortcuts**: Open the manager to add keyboard combos or CMD commands. Data is stored in `custom_shortcuts.json`.
- **Recent Actions**: The sidebar lists your last five executions, persisted in `recent_shortcuts.json`.
- **Settings**: Adjust language (`zh`/`en`), theme (dark/light), transparency, and trigger behavior from the Settings page.

## Project Structure
- `main.py` – application entry point and global keyboard listener.
- `keyboard_gui.py` – renders the on-screen keyboard, search, and recent executions.
- `detail_page.py` – shortcut detail view plus Windows API integration for execution.
- `custom_shortcuts_page.py` – CRUD interface for custom shortcuts and overrides.
- `shortcuts_data.py` – built-in shortcuts and merge logic with user data.
- `config.py`, `theme.py`, `localization.py` – configuration, theming, and i18n helpers.

Enjoy faster workflows and keep essential shortcuts at your fingertips.


