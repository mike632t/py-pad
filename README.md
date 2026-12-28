<a id="top"></a>

![Stars](https://img.shields.io/github/stars/mike632t/py-pad)

## py-pad - Preserving the memory of WordPad in python.

A lightweight rich-text document editor written in Python using GTK3.

Created as an exercise in using a large language model to generate the code
with minimal intervention (mostly just tidying up the comments and creating
this README!).

<p align="center">
  <img src="img/main-window.png" alt="main window" height=415 width="360">
  <img src="img/print-preview.png" alt="print preview" height=415 width="360">
</p>

### Requirements

* Python 2.7 or Python 3.x
* GTK 3 GTKspell 3


### Features

* Classic menu bar (`File`, `Edit`, `Search`, `View`, `Format`, `Tools`, `Help`) and toolbars.
* Text can be formatted using different fonts, sizes, styles, and colours.
* Numbered and unnumbered lists, paragraph alignment, indentation, and custom tab stops.
* User defined paragraph styles.
* Undo/Redo and bidirectional Find & Replace.
* Spell checker (GtkSpell 3).
* Print and Print preview.
* Reads and writes Rich Text Format (`.rtf`) files.
* Defaults to UTF-8 plain text for other file types.
* Compatible with both Python 2.7 and Python 3.x.

The interface consists of an application window with a menu bar, toolbars,
and the document workspace.

Each toolbar can be enabled and disabled using the `View` menu.

#### Character & Paragraph Formatting

Text  can be formatted using any system font, font size, colour, and may be
bold, italic, underlined, strike through, superscript or subscript.

Paragraphs  can be formatted using left, centre, right, alignment or  fully
justified, and can be numbered with configurable starting numbers and Roman
or alphabetic styles using the format tool bar or the menu.

By default tab stops are every 0.5" but custom tab stops can be defined for
each paragraph.  However, only left tabs are supported.

#### Paragraph Styles

Users  can create, modify and delete named paragraph styles that are  saved
in the document itself.  Styles can be applied using the Formatting toolbar
and combine  character formatting (font, size, colour, and attributes) with
paragraph alignment, indentation, line spacing, list formatting, and custom
tab stops.

#### Editing & Search

Editing actions are grouped into word-level Undo and Redo steps. Cut, Copy,
and  Paste preserve the formatting by default with an option to allow plain
text to be pasted without any formatting.

Find and replace support forward and backward searches.

#### File Handling & Printing

Documents saved with an `.rtf` extension are serialized as Rich Text Format
with character, paragraph, and list styling preserved.  Any other files are
treated as plain text.

A  print and print preview capability is provided that allows the page size
and orientation to be modified.


### User Interface

#### Menus

* **File** - `New`, `Open...`, `Save`, `Save As...`, `Page Setup...`, `Print...` and `Quit`.
* **Edit** - `Undo`, `Redo`, `Cut`, `Copy`, `Paste`, `Paste Unformatted`, and `Select All`.
* **Search** - `Find...`, `Find Next`, `Find Previous`, and `Replace...`.
* **View** - `Toolbar`, `Format Bar` and `Ruler`
* **Format** - `Font...`, `Paragraph...`, `Tabs...`, `Style...` and `Bullets and Numbering...`
* **Tools** - `Spellcheck`, `Language`
* **Help** - `About`

#### Standard Toolbar

Provides shortcuts to access file, printing, search, and editing functions.

* **File** - `New`, `Open`, `Save`, `Print`
* **Editing** - `Undo`, `Redo`, `Cut`, `Copy`, `Paste`,
* **Search** - `Find`

#### Formatting toolbar

Provides  shortcuts  that allow the user to modify the  font, list  format,
attributes, indentation and alignment.

* **Style** - `Style Name` - Drop-down selection for paragraph styles.
* **Font** - `Font Family`,`Font Size` - Drop-down selection of installed fonts and point sizes (`8` to `72` pt).
* **List Style** - Drop down selection for numbered and unnumbered list formats.
* **Spacing** - `Single`, `1.5`, `Double` - Line spacing.
* **Attributes** - `Bold`, `Italic`, `Underline` - Control text appearance.
* **Indentation** - `Decrease Indent`, `Increase indent` - Modify paragraph indentation.
* **Alignment** - `Left`, `Centre`, `Right`, `Justify` - Change the text justification.
* **Colour** - `Text Colour` - Change the text colour.


#### Keyboard Shortcuts

* **File** - `New` (`Ctrl+N`), `Open...` (`Ctrl+O`), `Save` (`Ctrl+S`), `Save As...` (`Ctrl+Shift+S`), `Print...` (`Ctrl+P`), and `Quit` (`Ctrl+Q`).
* **Edit** - `Undo` (`Ctrl+Z`), `Redo` (`Ctrl+Y`), `Cut` (`Ctrl+X`)(`Shift+Delete`), `Copy` (`Ctrl+C`), `Paste` (`Ctrl+V`)(`Shift-Insert`), `Paste Unformatted` (`Ctrl+Shift+V`), and `Select All` (`Ctrl+A`).
* **Search** - `Find...` (`Ctrl+F`), `Find Next` (`Ctrl+G`), `Find Previous` (`Ctrl+Shift+G`), and `Replace...` (`Ctrl+H`).
* **Attributes** - `Bold` (`Ctrl+B`), `Italic` (`Ctrl+I`), and `Underline` (`Ctrl+U`).
* **Modifiers** - Subscript (`Ctrl+=`), Superscript (`Ctrl+Shift+=`), Strike-through (`Ctrl+Shift+X`) , and `Hidden` (`Ctrl+Shift+H`).


### Installation

Install dependencies for Python 3.
```
$ sudo apt-get update
$ sudo apt-get install python3-gi-cairo
$ sudo apt-get install gir1.2-gtkspell3-3.0 enchant-2 hunspell-en-gb
$ sudo apt-get install python-is-python3
```

Install dependencies for Python 2.
```
$ sudo apt-get update
$ sudo apt-get install python-gi-cairo
$ sudo apt-get install gir1.2-gtkspell3-3.0 hunspell-en-gb
```
Note - Debian 11 and later releases no longer include Python 2.x.

Copy `py-pad.py` to `/usr/local/bin/`, and make it executable:

```bash
sudo cp py-pad.py /usr/local/bin/
sudo chmod +x /usr/local/bin/py-pad.py
```


### Desktop Integration

Creating a `.desktop` file allows you to integrate the application into the
desktop  environment as a recognised application rather than just a command
line script.

- **Adds it to the Applications Menu:** Appears automatically under **Applications -> Office** with its name, tool tip, and icon.
- **Populates "Open With" in File Managers:** Registers the handler for `.rtf` files in Caja, PCManFM, Thunar, and Nautilus.
- **Allows Panel Launchers & Desktop Shortcuts:** Lets you pin the icon to your panel or desktop.

#### Document Registration (System Wide)

To  register the application for all users, you need to create the  desktop
file in the `/usr/local/share/applications/` folder.

```bash
sudo nano /usr/local/share/applications/py-pad.desktop
```
```ini
[Desktop Entry]
Type=Application
Name=py-pad
GenericName=Rich Text Editor
Comment=A lightweight Word Processor
Exec=/usr/local/bin/py-pad.py %f
Icon=accessories-text-editor
Terminal=false
Categories=Office;WordProcessor;GTK;
MimeType=application/rtf;text/rtf;text/richtext;
StartupNotify=true
```
Refresh the system MIME associations and configure the default  handler for
`.rtf` files.

```bash
sudo update-desktop-database /usr/local/share/applications
xdg-mime default py-pad.desktop application/rtf text/rtf
```

#### Document Registration (Local User)

Create the local applications directory

```bash
mkdir -p ~/.local/share/applications
```
Create a `desktop` file in the local application directory.

```bash
nano ~/.local/share/applications/py-pad.desktop
```
```ini
[Desktop Entry]
Type=Application
Name=py-pad
GenericName=Rich Text Editor
Comment=A lightweight Word Processor
Exec=/usr/local/bin/py-pad.py %f
Icon=accessories-text-editor
Terminal=false
Categories=Office;WordProcessor;GTK;
MimeType=application/rtf;text/rtf;text/richtext;
StartupNotify=true
```
Refresh your local MIME associations and configure the default  handler for
`.rtf` files.

```bash
update-desktop-database ~/.local/share/applications
xdg-mime default py-pad.desktop application/rtf text/rtf
```

