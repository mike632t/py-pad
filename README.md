<a id="top"></a>

![Stars](https://img.shields.io/github/stars/mike632t/py-pad)

## py-pad - Preserving the memory of WordPad in python.

A  very lightweight and editor with the ability to read from plain text and
RTF  files  that is currently supports font, size,  colour,  bold,  italic,
underline and paragraph alignment.

Written for python 2 or python 3 using GTK3.

### Features

* Classic menu bar (`File`, `Edit`, `Format`, `Help`) and toolbar.
* Can read and write Rich Text Format (`.rtf`) files.
* Defaults to plain text for other file types.

### Requirements

* Python 2.7 or Python 3.x
* GTK 3 (`python-gi` / `PyGObject`)

### Usage

```text
Usage: py-pad.py [OPTION]... [FILE]
A very simple document editor using GTK3.

  -h, --help     display this help and exit
  -v, --version  output version information and exit
```


### Installation

Copy `py-pad.py` to `/usr/local/bin/`, and make it executable.

```bash
sudo cp py-pad.py /usr/local/bin/
sudo chmod +x /usr/local/bin/py-pad.py
```

### Desktop Integration & Document Registration

Creating a `.desktop` file integrates `py-pad` into the desktop environment
as a recognised application rather than just a command-line script.

- **Adds `py-pad` to the Applications Menu:** So it appears automatically under **Applications -> Office** with its name, tooltip, and icon.
- **Populates "Open With" in File Managers:** Tells the file manager that `py-pad` supports `.rtf` files.
- **Enables Double-Click File Opening (`%f`):** Allows `xdg-mime` to bind `.rtf` files to `py-pad` and pass clicked file paths straight to the script.
- **Allows Panel Launchers & Desktop Shortcuts:** Lets you pin `py-pad` to your panel or drag it onto your desktop.

#### System-Wide Registration

Create the desktop file.

```bash
sudo nano /usr/local/share/applications/py-pad.desktop
```

```ini
[Desktop Entry]
Type=Application
Name=py-pad
GenericName=Rich Text Editor
Comment=Preserving the memory of WordPad
Exec=/usr/local/bin/py-pad.py %f
Icon=accessories-text-editor
Terminal=false
Categories=Office;WordProcessor;GTK;
MimeType=application/rtf;text/rtf;text/richtext;
StartupNotify=true
```

Refresh system MIME associations and set `py-pad` as your default handler for `.rtf` files:

```bash
sudo update-desktop-database /usr/local/share/applications
xdg-mime default py-pad.desktop application/rtf text/rtf
```

#### Local User Registration

Create your local applications directory:

```bash
mkdir -p ~/.local/share/applications
```

Create `~/.local/share/applications/py-pad.desktop`:

```ini
[Desktop Entry]
Type=Application
Name=py-pad
GenericName=Rich Text Editor
Comment=Preserving the memory of WordPad
Exec=/usr/local/bin/py-pad.py %f
Icon=accessories-text-editor
Terminal=false
Categories=Office;WordProcessor;GTK;
MimeType=application/rtf;text/rtf;text/richtext;
StartupNotify=true
```

Refresh MIME associations and set `py-pad` as the default handler for `.rtf` files:

```bash
update-desktop-database ~/.local/share/applications
xdg-mime default py-pad.desktop application/rtf text/rtf
```
