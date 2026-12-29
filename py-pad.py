#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
#  py-pad
#
#  Preserving the memory of WordPad.
#
#  A not quite so simple document editor using GTK3.
#
#  This  program is free software: you can redistribute it and/or modify it
#  under  the  terms of the GNU General Public License as published  by the
#  Free  Software  Foundation, either version 3 of the License, or (at your
#  option) any later version.
#
#  This  program  is  distributed in the hope that it will  be  useful, but
#  WITHOUT   ANY   WARRANTY;   without even   the   implied   warranty   of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
#  Public License for more details.
#
#  You should have received a copy of the GNU General Public License  along
#  with this program.  If not, see <http://gnu.org>.
#
#  28 Nov 26   0.1   - Initial version - MT
#              0.2   - Added menu and default toolbar - MT
#  29 Nov 26         - Resets the work space before loading a new  document
#                      even if the load is cancelled - MT
#              0.3   - Improved compatibility added support for hex escapes
#                      and tabs as well as skipping metadata groups - MT
#                    - Fixed typos in version checking - MT
#  11 Dec 26   0.4   - Added formatting toolbar - MT
#                    - Added support for numbered and unnumbered lists - MT
#                    - Can set initial value for numbered lists - MT
#                    - Only display base name in title bar - MT
#  13 Dec 26   0.5   - Separated structured document model (paragraphs,
#                      lists, runs) from the text buffer - MT
#                    - Added support for numbered and unnumbered lists back
#                      to refactored code - MT
#                    - Fixed scrolling - MT
#  13 Dec 26   0.6   - Implemented a pair of stacks to enable undo and redo
#                      operations - MT
#                    - Fixed crash when deleting multiple list items - MT
#  14 Dec 26         - Added printing - MT
#                    - Added missing icon for justified text to  formatting
#                      toolbar - MT
#                    - Tidied up variable names - MT
#  15 Dec 26         - Added left and first-line paragraph indentation - MT
#                    - Print preview works - MT
#                    - Copy and paste formatted text - MT
#                    - Group character insertions and deletions together so
#                      undo or redo operations operate on whole words - MT
#                    - Updated find to allow bidirectional searches - MT
#                    - Added search and replace - MT
#  16 Dec 26         - Fixed bullet and paragraph indentation - MT
#                    - Added paste unformatted text to menu - MT
#                    - Preserve  paragraph indentation when inserting a new
#                      paragraph - MT
#                    - Allow the user to select the file type when  opening
#                      or saving a file so they can choose to select either
#                      rich  text (*.rtf) or All Files (anything other than
#                      a file containing RTF is treated as plain text) - MT
#                    - Added two icons to the format toolbar to increase or
#                      decrease the indentation of a paragraph - MT
#  17 Dec 26         - Fixed document workspace so it is resized  correctly
#                      when the page size is changed - MT
#             (0030) - Added page setup to the menu and use a single dialog
#                      box for numbered lists and bullet points - MT
#                    - Fixed double-deletion bug when typing over an active
#                      text selection - MT
#                    - Added subscript and superscript formats with toolbar
#                      buttons and keyboard short cuts - MT
#                    - Attempt to pass thru any unrecognized RTF tags - MT
#              0.7   - Added spell checking using GTK spell - MT
#  18 Dec 26         - Added support for strikethrough and hidden text - MT
#                    - Added Paste Unformatted option - MT
#                    - Preserves meta data tags when saving - MT
#                    - Remembers paragraph indentation when starting a  new
#                      paragraph - MT
#                    - Preserve formatting when spell checking - MT
#             (0040) - Added  labels to toolbar buttons so when the toolbar
#                      overflows the labels are displayed instead - MT
#  19 Dec 26   0.8   - Clear meta data when creating a new document - MT
#                    - Don't spellcheck words with numbers, superscripts or
#                      unicode characters (this will crash GTK spell!) - MT
#                    - Added support for line spacing - MT
#                    - Tidied up paragraph dialog box - MT
#                    - Fix cursor scroll offset to use document margin - MT
#              0.9   - Added limited support for tab stops - MT
#  21 Dec 26         - Allow some fonts to be excluded (keeps the drop down
#                      list manageable) - MT
#                    - Included font family tags when saving to allow other
#                      programs  to make an informed choice when loading  a
#                      document on a system with different fonts - MT
#                    - Separated the default font and the default font size
#                      for clarity - MT
#  22 Dec 26   0.10  - Added support for predefined paragraph styles - MT
#                    - Additional  styles can be defined in a document  and
#                      any styles are stored with each document when it  is
#                      saved - MT
#                    - Users can now create, modify and delete styles - MT
#  26 Dec 26         - Fixed issues in RTF when savign styles - MT
#                    - Styles are now inherit the properties of the current
#                      style - MT
#                    - Included changes to styles in Undo/Redo - MT
#                    - Styles  can be pinned allowing then to be applied to
#                      the next paragraph automatically - MT
#                    - Preserved  named styles across direct  emphasis  and
#                      tab/indent overrides while updating empty lines - MT
#                    - Added a common colour chooser dialog  - MT
#                    - Apply  styles to new paragraphs and redraw to update
#                      cursor position - MT
#                    - List bullets and numbers can be formatted separately
#                      from the text - MT
#                    - Fixed toolbar font dropdown size - MT
#                    - Added Shift+Delete shortcut - MT
#             (0063) - Fixed tab stop positions for indented paragraphs and
#                      refresh ruler on cursor moves - MT
#                    - Renamed _pn to _numbering  - MT
#                    - Force user to select an action on exit if a document
#                      has been modified - MT
#  26 Dec 26         - Updated font dialog to match style font dialog - MT
#                    - Fixed indentation in print preview - MT
#                    - Fixed the print preview layout - MT
#              0.11  - Open a new document if file doesn't exist - MT
#                    - Fixed tab stop alignment in list items -MT
#  28 Dec 26         - Improved compliance with RTF standards used by other
#                      word processors - MT
#                    - Added support for hidden text - MT
#                    - Updated ruler bar to include markers left, right and
#                      first line indentation - MT
#                    - Replaced  buttons on the print preview window with a
#                      toolbar - MT
#                    - Added 'Ctrl+Space' to reset any font attributes - MT
#                    - Tweaked print preview toolbar layout - MT
#                    - Skip embedded picture, field-instruction, and object
#                      groups  when loading RTF files to prevent hangs  and
#                      format tables using tabs and line breaks - MT
#                    - Automatically add new tab stops if a new position is
#                      defined and the user clicks on OK - MT
#             (0079) - Allow tab stops to be positioned every 1/16" - MT
#
#  To Do:            - Support for tables, images and headers/footers.
#                    - Add multi document interface.
#
#  Issues:           - Tabs can only be Left aligned.
#                    - Trailing white space do not wrap to next line.
#                    - Nested lists are not supported.
#
#

import os, sys, signal
import cairo
import re
import gi

NAME = "py-pad"
VERSION = "0.11.0079"
DATE = "28 Dec 26"
AUTHOR = "MT"

DEFAULT_WIDTH = 900  # Initial windows size
DEFAULT_HEIGHT = 1024
PAGE_WIDTH = 680
PAPER_WIDTH = 11906  # A4 paper width in twips (210 mm / 595.3 pt).
PAGE_HEIGHT = 900
PAPER_HEIGHT = 16838  # A4 paper height in twips (297 mm / 841.9 pt).
TOP_MARGIN = 50
BOTTOM_MARGIN = 50
LEFT_MARGIN = 50
RIGHT_MARGIN = 50
DEFAULT_FONT = "Sans"
DEFAULT_FONT_SIZE = "11"
DEFAULT_STYLE = "Normal"
EXCLUDED_FONTS = ["MathJax"]

PARAGRAPH_STYLES = [
  ("Normal", {
    "style_id": 0, "next_style": "Normal",
    "align": "left", "left_indent": 0, "first_indent": 0, "right_indent": 0,
    "space_before": 0, "space_after": 0, "line_spacing": 240,
    "keep_next": False, "list_style": "none", "tab_stops": [],
    "font": "Sans", "size": 11.0, "bold": False, "italic": False, "underline": False, "rgba": None
  })
#   ("List", {
#     "style_id": 1, "next_style": "List",
#     "align": "left", "left_indent": 0, "first_indent": 0, "right_indent": 0,
#     "space_before": 0, "space_after": 60, "line_spacing": 240,
#     "keep_next": False, "list_style": "bullet", "tab_stops": [],
#     "font": "Sans", "size": 11.0, "bold": False, "italic": False, "underline": False, "rgba": None
#   }),
#   ("Title", {
#     "style_id": 2, "next_style": "Normal",
#     "align": "left", "left_indent": 0, "first_indent": 0, "right_indent": 0,
#     "space_before": 0, "space_after": 120, "line_spacing": 240,
#     "keep_next": True, "list_style": "none", "tab_stops": [],
#     "font": "Sans", "size": 24.0, "bold": False, "italic": False, "underline": False, "rgba": None
#   }),
#   ("Sub-title", {
#     "style_id": 3, "next_style": "Normal",
#     "align": "left", "left_indent": 0, "first_indent": 0, "right_indent": 0,
#     "space_before": 0, "space_after": 160, "line_spacing": 240,
#     "keep_next": True, "list_style": "none", "tab_stops": [],
#     "font": "Sans", "size": 12.0, "bold": False, "italic": True, "underline": False,
#     "rgba": (0.3490, 0.3490, 0.3490, 1.0)
#   }),
#   ("Section Title", {
#     "style_id": 4, "next_style": "Normal",
#     "align": "left", "left_indent": 0, "first_indent": 0, "right_indent": 0,
#     "space_before": 0, "space_after": 160, "line_spacing": 240,
#     "keep_next": True, "list_style": "none", "tab_stops": [],
#     "font": "Sans", "size": 11.0, "bold": False, "italic": True, "underline": False,
#     "rgba": (0.3490, 0.3490, 0.3490, 1.0)
#   }),
#   ("Quote", {
#     "style_id": 5, "next_style": "Normal",
#     "align": "center", "left_indent": 720, "first_indent": 0, "right_indent": 720,
#     "space_before": 120, "space_after": 120, "line_spacing": 276,
#     "keep_next": False, "list_style": "none", "tab_stops": [],
#     "font": "Sans", "size": 11.0, "bold": False, "italic": True, "underline": False,
#     "rgba": (0.2510, 0.2510, 0.2510, 1.0)
#   }),
#   ("Code", {
#     "style_id": 6, "next_style": "Code",
#     "align": "left", "left_indent": 360, "first_indent": 0, "right_indent": 0,
#     "space_before": 80, "space_after": 80, "line_spacing": 240,
#     "keep_next": False, "list_style": "none",
#     "tab_stops": [(720, "left"), (1440, "left"), (2160, "left"), (2880, "left")],
#     "font": "Monospace", "size": 10.0, "bold": False, "italic": False, "underline": False, "rgba": None
#   }),
  ]

gi.require_version("PangoCairo", "1.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, GLib, GdkPixbuf, Pango, PangoCairo

try:
  gi.require_version("GtkSpell", "3.0")
  from gi.repository import GtkSpell
  _GTKSPELL_AVAILABLE = True
except (ImportError, ValueError):
  GtkSpell = None
  _GTKSPELL_AVAILABLE = False

if sys.version_info[0] >= 3:
  _unichr = chr
  _unicode = str
else:
  _unichr = unichr
  _unicode = unicode

#
#-- Command-line interface helpers.
#

def _about():
  # Write command-line usage instructions to standard output and exit.
  sys.stdout.write(
    "Usage: " + os.path.basename(sys.argv[0]) + " [OPTION]... [FILE]\n"
    "A very simple document editor using GTK3.\n\n"
    "  -h, --help     display this help and exit\n"
    "  -v, --version  output version information and exit\n"
  )
  raise SystemExit


def _version():
  # Write program version and GPLv3+ license summary to standard output and exit.
  sys.stdout.write(
    os.path.basename(sys.argv[0]) + " " + VERSION + "\n"
    "License GPLv3+: GNU GPL version 3 or later <https://gnu.org>.\n"
    "This is free software: you are free to change and redistribute it.\n"
  )
  raise SystemExit


def _error(_message):
  # Write a formatted error message to standard error and exit.
  sys.stderr.write(os.path.basename(sys.argv[0]) + ": " + _message + "\n")
  raise SystemExit


class _text_run(object):
  # Represent a contiguous span of text sharing identical character styling.

  def __init__(self, _text="", _font="Sans", _size=11.0,
               _bold=False, _italic=False, _underline=False,
               _rgba=None, _script="normal", _extra_rtf="",
               _strike=False, _hidden=False):
    # Initialize a styled text run, keeping _rgba as None for automatic default colour.
    self.text = _text  # Plain text content of this run.
    self.font = _font  # Font family name.
    self.size = float(_size)  # Font size in points.
    self.bold = bool(_bold)  # Bold weight flag.
    self.italic = bool(_italic)  # Italic slant flag.
    self.underline = bool(_underline)  # Underline decoration flag.
    self.rgba = tuple(_rgba) if _rgba is not None else None  # Normalized (r, g, b, a) colour, or None for auto.
    self.script = _script if _script in ("normal", "sub", "super") else "normal"  # Baseline script mode.
    self.extra_rtf = _extra_rtf  # Preserved unknown RTF control words for round-trip fidelity.
    self.strike = bool(_strike)  # Strikethrough decoration flag.
    self.hidden = bool(_hidden)  # Hidden text flag (RTF \v).
    _result = None
    return _result

  def _same_style(self, _other):
    # Return True when two runs share identical character formatting.
    _result = (
        self.font == _other.font
        and abs(self.size - _other.size) < 1e-6
        and self.bold == _other.bold
        and self.italic == _other.italic
        and self.underline == _other.underline
        and self.strike == _other.strike
        and self.hidden == _other.hidden
        and self.script == _other.script
        and self.rgba == _other.rgba
        and self.extra_rtf == _other.extra_rtf
    )
    return _result

  def _clone(self, _new_text=None):
    # Create a shallow style copy of this run with optional replacement text.
    _text = self.text if _new_text is None else _new_text
    _result = _text_run(_text, self.font, self.size,
                        self.bold, self.italic, self.underline,
                        self.rgba, self.script, self.extra_rtf,
                        self.strike, self.hidden)
    return _result

class _paragraph(object):
  # Represent a single paragraph with alignment, list metadata, and ordered text runs.

  def __init__(self, _align=None, _list_style=None, _list_start=1, _runs=None,
               _left_indent=None, _first_indent=None, _extra_rtf="",
               _space_before=None, _space_after=None, _line_spacing=None,
               _right_indent=None, _page_break_before=False, _keep=False, _keep_next=None,
               _tab_stops=None, _style_name=None, _list_marker_style=None):

    # Initialize paragraph attributes, loading unspecified defaults from PARAGRAPH_STYLES.
    def _get_paragraph_style(_target_name):
      # Return the style property dictionary for _target_name from PARAGRAPH_STYLES, falling back to Normal.
      _matched = None
      _fallback = None
      _index = 0
      while _index < len(PARAGRAPH_STYLES) and _matched is None:
        _entry_name, _entry_props = PARAGRAPH_STYLES[_index]
        if _entry_name == _target_name:
          _matched = _entry_props
        if _entry_name == DEFAULT_STYLE:
          _fallback = _entry_props
        _index += 1
      if _matched is not None:
        _result = _matched
      elif _fallback is not None:
        _result = _fallback
      else:
        _result = {}
      return _result

    self.style_name = _style_name  # Named paragraph style (e.g. "Normal", "Heading 1"), or None if unstyled/customized.
    if self.style_name:
      _style_def = _get_paragraph_style(self.style_name)
    else:
      _style_def = _get_paragraph_style(DEFAULT_STYLE)
    self.align = _align if _align is not None else _style_def.get("align", "left")  # Justification mode.
    self.list_style = _list_style if _list_style is not None else _style_def.get("list_style", "none")  # List type.
    self.list_start = int(_list_start)  # Starting sequence number for ordered list blocks.
    self.list_marker_style = (
      _list_marker_style._clone(u"") if _list_marker_style is not None else None
    )  # Explicit _text_run template for bullet/number styling, or None to inherit from first text run.
    self.runs = list(_runs) if _runs is not None else []  # Ordered list of _text_run instances.
    _raw_left = _left_indent if _left_indent is not None else _style_def.get("left_indent", 0)
    _min_left = -720 if self.list_style != "none" else 0
    self.left_indent = max(_min_left, int(_raw_left))  # User left paragraph indent in twips.
    _raw_first = _first_indent if _first_indent is not None else _style_def.get("first_indent", 0)
    self.first_indent = int(_raw_first)  # User first-line indent offset in twips (signed).
    _raw_right = _right_indent if _right_indent is not None else _style_def.get("right_indent", 0)
    self.right_indent = max(0, int(_raw_right))  # User right paragraph indent in twips.
    _raw_before = _space_before if _space_before is not None else _style_def.get("space_before", 0)
    self.space_before = max(0, int(_raw_before))  # Vertical spacing above paragraph in twips.
    _raw_after = _space_after if _space_after is not None else _style_def.get("space_after", 0)
    self.space_after = max(0, int(_raw_after))  # Vertical spacing below paragraph in twips.
    _raw_spacing = _line_spacing if _line_spacing is not None else _style_def.get("line_spacing", 240)
    self.line_spacing = max(240, int(_raw_spacing))  # Line spacing multiplier in 240ths of a line (240 = Single).
    self.page_break_before = bool(_page_break_before)  # Force paragraph onto a new page when True (\pagebb).
    self.keep = bool(_keep)  # Keep all lines of this paragraph together on one page when True (\keep).
    _raw_keep_next = _keep_next if _keep_next is not None else _style_def.get("keep_next", False)
    self.keep_next = bool(_raw_keep_next)  # Keep this paragraph with the following paragraph when True (\keepn).
    _raw_tabs = _tab_stops if _tab_stops is not None else _style_def.get("tab_stops", [])
    _normalized_tabs = []
    if _raw_tabs:
      for _entry in _raw_tabs:
        if isinstance(_entry, (tuple, list)):
          _pos_twips = max(0, int(_entry[0]))
          _tab_align = _entry[1] if len(_entry) > 1 and _entry[1] in ("left", "center", "right", "decimal") else "left"
        else:
          _pos_twips = max(0, int(_entry))
          _tab_align = "left"
        _normalized_tabs.append((_pos_twips, _tab_align))
      _normalized_tabs.sort(key=lambda _item: _item[0])
    self.tab_stops = _normalized_tabs  # Ordered list of (position_twips, align) custom tab stops.
    self.extra_rtf = _extra_rtf if _extra_rtf is not None else ""  # Preserved unknown paragraph-level RTF control words.
    _result = None
    return _result

  def _plain_text(self):
    # Return the concatenated plain text of all runs in this paragraph (excluding list markers).
    _result = u"".join(_run.text for _run in self.runs)
    return _result

  def _length(self):
    # Return the total character count of this paragraph's content runs.
    _result = sum(len(_run.text) for _run in self.runs)
    return _result

  def _normalize(self):
    # Merge adjacent runs with identical formatting and discard empty runs.
    _merged = []
    for _run in self.runs:
      if len(_run.text) > 0:
        if _merged and _merged[-1]._same_style(_run):
          _merged[-1].text += _run.text
        else:
          _merged.append(_run)
    self.runs = _merged

class _document_model(object):
  # Store the complete structured document as an ordered list of paragraphs and runs.

  def __init__(self, _default_font=DEFAULT_FONT, _default_size=DEFAULT_FONT_SIZE):
    #  Initialize document defaults, style table, paragraph list, page geometry in twips, and undo stacks.
    self.default_font = _default_font  # Base font family name for unstyled text.
    self.default_size = float(_default_size)  # Base point size for unstyled text.
    self.paper_width = PAPER_WIDTH  # A4 paper width in twips (210 mm / 595.3 pt).
    self.paper_height = PAPER_HEIGHT  # A4 paper height in twips (297 mm / 841.9 pt).
    self.margin_left = LEFT_MARGIN * 20  # Left page margin in twips (20 twips per pt).
    self.margin_right = RIGHT_MARGIN * 20  # Right page margin in twips (20 twips per pt).
    self.margin_top = TOP_MARGIN * 20  # Top page margin in twips (20 twips per pt).
    self.margin_bottom = BOTTOM_MARGIN * 20  # Bottom page margin in twips (20 twips per pt).
    self.extra_header_rtf = ""  # Preserved unknown RTF header control words and groups.
    self.styles = []  # Active document paragraph styles initialized from PARAGRAPH_STYLES.
    for _style_name, _style_props in PARAGRAPH_STYLES:
      self.styles.append((_style_name, dict(_style_props)))
    self.paragraphs = [_paragraph(_style_name=DEFAULT_STYLE)]  # Start a new document in the Normal paragraph style.
    self.modified = False  # Track whether edits have occurred since last load or save.
    self._undo_stack = []  # Stack of (cloned_paragraphs, page_geom, cursor_pos) snapshots.
    self._redo_stack = []  # Stack of undone (cloned_paragraphs, page_geom, cursor_pos) snapshots.
    self._last_undo_key = None  # Active word-coalescing group key, or None between groups.
    _result = None
    return _result

  def _apply_run_style(self, _start_para, _start_offset, _end_para, _end_offset, **_attrs):
    # Update character style attributes over a selection, clearing named style only on font or size changes.
    if (_start_para, _start_offset) > (_end_para, _end_offset):
      _start_para, _start_offset, _end_para, _end_offset = _end_para, _end_offset, _start_para, _start_offset  # Normalize reversed selection bounds.
    _clears_style = ("font" in _attrs or "size" in _attrs)  # Detach named style only when font family or size changes.
    for _para_index in range(_start_para, _end_para + 1):
      _para = self.paragraphs[_para_index]
      if _clears_style:
        _para.style_name = None  # Clear named style when font family or point size is overridden.
      _sel_from = _start_offset if _para_index == _start_para else 0  # Clamp slice start to this paragraph.
      _sel_to = _end_offset if _para_index == _end_para else _para._length()  # Clamp slice end to this paragraph.
      if _sel_from < _sel_to:
        _new_runs = []
        _pos = 0
        for _run in _para.runs:
          _run_end = _pos + len(_run.text)
          if _run_end <= _sel_from or _pos >= _sel_to:
            _new_runs.append(_run)  # Keep runs completely outside the selection unchanged.
          else:
            if _pos < _sel_from:
              _new_runs.append(_run._clone(_run.text[:_sel_from - _pos]))  # Preserve un-selected leading slice.
            _mid_from = max(_pos, _sel_from) - _pos
            _mid_to = min(_run_end, _sel_to) - _pos
            _styled = _run._clone(_run.text[_mid_from:_mid_to])  # Clone selected slice and apply new attributes.
            for _key, _val in _attrs.items():
              setattr(_styled, _key, _val)
            _new_runs.append(_styled)
            if _run_end > _sel_to:
              _new_runs.append(_run._clone(_run.text[_sel_to - _pos:]))  # Preserve un-selected trailing slice.
          _pos = _run_end
        _para.runs = _new_runs
        _para._normalize()  # Merge adjacent runs with identical formatting.
        _explicit_marker = getattr(_para, "list_marker_style", None)
        if _explicit_marker is not None and len(_para.runs) > 0:
          _first_run = _para.runs[0]
          if (
            _explicit_marker.font == _first_run.font
            and abs(_explicit_marker.size - _first_run.size) < 1e-6
            and _explicit_marker.bold == _first_run.bold
            and _explicit_marker.italic == _first_run.italic
            and _explicit_marker.rgba == _first_run.rgba
          ):
            _para.list_marker_style = None  # Clear redundant marker override once it matches the first text run.
    self.modified = True
    _result = None
    return _result

  def _apply_marker_style(self, _para_indices, **_attrs):
    # Update explicit list_marker_style on _para_indices, clearing it to None when it matches the first text run.
    _allowed_attrs = ("font", "size", "bold", "italic", "rgba")
    for _para_index in _para_indices:
      if 0 <= _para_index < len(self.paragraphs):
        _para = self.paragraphs[_para_index]
        if _para.list_style != "none":
          if getattr(_para, "list_marker_style", None) is not None:
            _marker_run = _para.list_marker_style._clone(u"")
          elif len(_para.runs) > 0:
            _marker_run = _para.runs[0]._clone(u"")
          else:
            _marker_run = self._style_at(_para_index, 0)
          for _key, _val in _attrs.items():
            if _key in _allowed_attrs:
              setattr(_marker_run, _key, _val)
          _marker_run.underline = False
          _marker_run.strike = False
          _marker_run.hidden = False
          _marker_run.script = "normal"
          if len(_para.runs) > 0:
            _first_run = _para.runs[0]
            _matches_text = (
              _marker_run.font == _first_run.font
              and abs(_marker_run.size - _first_run.size) < 1e-6
              and _marker_run.bold == _first_run.bold
              and _marker_run.italic == _first_run.italic
              and _marker_run.rgba == _first_run.rgba
            )
            _para.list_marker_style = None if _matches_text else _marker_run
          else:
            _para.list_marker_style = _marker_run
    self.modified = True
    _result = None
    return _result

  def _apply_named_style(self, _start_para, _end_para, _style_name):
    # Apply a named paragraph style (character + paragraph properties) across a paragraph range.
    if _start_para > _end_para:
      _start_para, _end_para = _end_para, _start_para  # Normalize reversed paragraph selection bounds.
    _props = None  # Look up _style_name in self.styles.
    _s_idx = 0
    while _s_idx < len(self.styles) and _props is None:
      if self.styles[_s_idx][0] == _style_name:
        _props = self.styles[_s_idx][1]  # Found matching style property dictionary.
      _s_idx += 1
    if _props is not None:
      for _para_index in range(_start_para, _end_para + 1):
        if 0 <= _para_index < len(self.paragraphs):
          _para = self.paragraphs[_para_index]  # Target paragraph in the document model.
          _para.style_name = _style_name  # Record active named style on paragraph.
          _para.align = _props.get("align", "left")  # Apply style paragraph alignment.
          _para.left_indent = int(_props.get("left_indent", 0))  # Apply style left indentation in twips.
          _para.first_indent = int(_props.get("first_indent", 0))  # Apply style first-line indentation in twips.
          _para.right_indent = int(_props.get("right_indent", 0))  # Apply style right indentation in twips.
          _para.space_before = int(_props.get("space_before", 0))  # Apply style space-before in twips.
          _para.space_after = int(_props.get("space_after", 0))  # Apply style space-after in twips.
          _para.line_spacing = max(240, int(_props.get("line_spacing", 240)))  # Apply style line spacing.
          _para.keep_next = bool(_props.get("keep_next", False))  # Apply style keep-with-next flag.
          _para.page_break_before = bool(_props.get("page_break_before", False))  # Apply style page-break-before.
          _para.list_style = _props.get("list_style", "none")  # Apply style list formatting.
          if _para.list_style == "none":
            _para.list_start = 1  # Reset sequence start when style is non-list.
          _para.tab_stops = list(_props.get("tab_stops", []))  # Apply style custom tab stops.
          _plain = _para._plain_text()  # Extract plain text to rebuild run with style character properties.
          _para.runs = [
            _text_run(
              _plain,
              _props.get("font", self.default_font),
              float(_props.get("size", self.default_size)),
              bool(_props.get("bold", False)),
              bool(_props.get("italic", False)),
              bool(_props.get("underline", False)),
              _props.get("rgba", None),
              _strike=bool(_props.get("strike", False))
            )
          ]  # Replace paragraph runs with uniform style character run.
          _para._normalize()  # Normalize run structure.
      self.modified = True  # Flag document as modified after named style application.
    _result = None
    return _result

  def _apply_paragraph_style(self, _start_para, _end_para, _align=None,
                            _list_style=None, _list_start=None,
                            _left_indent=None, _first_indent=None,
                            _space_before=None, _space_after=None,
                            _line_spacing=None, _right_indent=None,
                            _page_break_before=None, _keep=None, _keep_next=None,
                            _tab_stops=None, _list_marker_style=None, _clear_marker_style=False):
    # Apply alignment, list properties, marker style, indentation, spacing, or tab stops across paragraphs.
    if _start_para > _end_para:
      _start_para, _end_para = _end_para, _start_para  # Normalize reversed paragraph selection bounds.
    _normalized_tabs = None  # Hold sorted (position_twips, align) list when tab stops are updated.
    if _tab_stops is not None:
      _normalized_tabs = []  # Build normalized tab stop list.
      for _entry in _tab_stops:
        if isinstance(_entry, (tuple, list)):
          _pos_twips = max(0, int(_entry[0]))  # Clamp tab stop position to non-negative twips.
          _tab_align = _entry[1] if len(_entry) > 1 and _entry[1] in ("left", "center", "right", "decimal") else "left"
        else:
          _pos_twips = max(0, int(_entry))  # Convert scalar twip offset to non-negative integer.
          _tab_align = "left"  # Default scalar tab stops to left alignment.
        _normalized_tabs.append((_pos_twips, _tab_align))  # Record normalized (twips, align) pair.
      _normalized_tabs.sort(key=lambda _item: _item[0])  # Keep custom tab stops sorted ascending by position.

    for _para_index in range(_start_para, _end_para + 1):
      if 0 <= _para_index < len(self.paragraphs):
        _para = self.paragraphs[_para_index]  # Target paragraph in the document model.
        if _align is not None or _list_style is not None:
          _para.style_name = None  # Clear named style when alignment or list mode is overridden.
        if _align is not None:
          _para.align = _align  # Update paragraph justification ("left", "center", "right", or "justify").
        if _list_style is not None:
          _para.list_style = _list_style  # Set or clear list formatting.
          if _list_style == "none":
            _para.list_start = 1  # Reset start sequence counter when disabling lists.
            _para.list_marker_style = None  # Clear explicit marker style when list mode is turned off.
        if _list_start is not None and _para_index == _start_para:
          _para.list_start = max(1, int(_list_start))  # Store starting sequence number on first selected paragraph.
        if _clear_marker_style:
          _para.list_marker_style = None  # Revert bullet/number marker to inherit from paragraph text.
        elif _list_marker_style is not None:
          _para.list_marker_style = _list_marker_style._clone(u"")  # Store explicit marker style template.
        if _left_indent is not None:
          _min_left = -720 if _para.list_style != "none" else 0  # Allow hanging list offsets down to -0.50 in.
          _para.left_indent = max(_min_left, int(_left_indent))  # Store user left indentation in twips.
        if _first_indent is not None:
          _para.first_indent = int(_first_indent)  # Store signed user first-line indentation offset in twips.
        if _right_indent is not None:
          _para.right_indent = max(0, int(_right_indent))  # Store user right indentation in twips.
        if _space_before is not None:
          _para.space_before = max(0, int(_space_before))  # Store vertical spacing above paragraph in twips.
        if _space_after is not None:
          _para.space_after = max(0, int(_space_after))  # Store vertical spacing below paragraph in twips.
        if _line_spacing is not None:
          _para.line_spacing = max(240, int(_line_spacing))  # Store line spacing multiplier in 240ths of a line.
        if _page_break_before is not None:
          _para.page_break_before = bool(_page_break_before)  # Store page-break-before flag (\pagebb).
        if _keep is not None:
          _para.keep = bool(_keep)  # Store keep-lines-together flag (\keep).
        if _keep_next is not None:
          _para.keep_next = bool(_keep_next)  # Store keep-with-next flag (\keepn).
        if _normalized_tabs is not None:
          _para.tab_stops = list(_normalized_tabs)  # Store sorted custom tab stops as (position_twips, align) tuples.
    self.modified = True  # Flag document as modified after applying paragraph changes.
    _result = None
    return _result

  def _can_undo(self):
    # Return True when at least one undo snapshot is available.
    _result = len(self._undo_stack) > 0
    return _result

  def _can_redo(self):
    # Return True when at least one redo snapshot is available.
    _result = len(self._redo_stack) > 0
    return _result

  def _clear(self):
    #  Reset the document, page geometry, active styles, and undo stacks back to default A4 settings.
    self.paper_width = PAPER_WIDTH  # A4 paper width in twips (210 mm / 595.3 pt).
    self.paper_height = PAPER_HEIGHT  # A4 paper height in twips (297 mm / 841.9 pt).
    self.margin_left = LEFT_MARGIN * 20  # Left page margin in twips (20 twips per pt).
    self.margin_right = RIGHT_MARGIN * 20  # Right page margin in twips (20 twips per pt).
    self.margin_top = TOP_MARGIN * 20  # Top page margin in twips (20 twips per pt).
    self.margin_bottom = BOTTOM_MARGIN * 20  # Bottom page margin in twips (20 twips per pt).
    self.styles = []  # Restore active document styles back to PARAGRAPH_STYLES defaults.
    for _style_name, _style_props in PARAGRAPH_STYLES:
      self.styles.append((_style_name, dict(_style_props)))
    self.paragraphs = [_paragraph(_style_name=DEFAULT_STYLE)]  # Reset to a single Normal paragraph.
    self.extra_header_rtf = ""
    self.modified = False
    self._undo_stack = []
    self._redo_stack = []
    self._last_undo_key = None
    _result = None
    return _result

  def _clone_paragraphs(self, _paragraphs=None):
    # Return a deep copy of _paragraphs (defaulting to self.paragraphs) and all contained _text_run objects.
    _source = _paragraphs if _paragraphs is not None else self.paragraphs
    _cloned_list = []
    for _para in _source:
      _cloned_runs = [_run._clone() for _run in _para.runs]
      _marker_clone = (
        _para.list_marker_style._clone(u"")
        if getattr(_para, "list_marker_style", None) is not None
        else None
      )
      _cloned_list.append(
        _paragraph(
          _para.align, _para.list_style, _para.list_start, _cloned_runs,
          _para.left_indent, _para.first_indent, _para.extra_rtf,
          _para.space_before, _para.space_after, _para.line_spacing,
          _para.right_indent, _para.page_break_before, _para.keep, _para.keep_next,
          list(_para.tab_stops), _para.style_name, _marker_clone
        )
      )
    _result = _cloned_list
    return _result

  def _delete_range(self, _start_para, _start_offset, _end_para, _end_offset):
    # Remove all text and paragraph breaks between (_start_para, _start_offset) and (_end_para, _end_offset).
    if (_start_para, _start_offset) > (_end_para, _end_offset):
      _start_para, _start_offset, _end_para, _end_offset = _end_para, _end_offset, _start_para, _start_offset
    _start_para = max(0, min(_start_para, len(self.paragraphs) - 1))
    _end_para = max(0, min(_end_para, len(self.paragraphs) - 1))
    _first = self.paragraphs[_start_para]
    _last = self.paragraphs[_end_para]
    _start_offset = max(0, min(_start_offset, _first._length()))
    _end_offset = max(0, min(_end_offset, _last._length()))

    if (_start_para + 1 == _end_para and _start_offset == 0 and _end_offset == 0
        and _first._length() == 0 and _first.list_style == "none" and _last.list_style != "none"):
      # Delete the empty line immediately above a list item so the list item moves up intact.
      del self.paragraphs[_start_para]
    else:
      # Preserve runs strictly before _start_offset in _first and strictly after _end_offset in _last.
      _head_runs = []
      _pos = 0
      for _run in _first.runs:
        _run_end = _pos + len(_run.text)
        if _run_end <= _start_offset:
          _head_runs.append(_run)
        elif _pos < _start_offset:
          _head_runs.append(_run._clone(_run.text[:_start_offset - _pos]))
        _pos = _run_end
      _tail_runs = []
      _pos = 0
      for _run in _last.runs:
        _run_end = _pos + len(_run.text)
        if _pos >= _end_offset:
          _tail_runs.append(_run)
        elif _run_end > _end_offset:
          _tail_runs.append(_run._clone(_run.text[_end_offset - _pos:]))
        _pos = _run_end
      _first.runs = _head_runs + _tail_runs
      _first._normalize()
      if _end_para > _start_para:
        # Delete any intermediate and trailing paragraphs spanned by the selection.
        del self.paragraphs[_start_para + 1 : _end_para + 1]

    if len(self.paragraphs) == 0:
      self.paragraphs = [_paragraph()]
    self.modified = True
    _result = (_start_para, _start_offset)
    return _result

  def _format_list_marker(self, _para_index):
    # Build the rendered marker prefix string (bullet, decimal, alphabetic, or Roman numeral).
    _result = u""
    if 0 <= _para_index < len(self.paragraphs):
      _para = self.paragraphs[_para_index]
      if _para.list_style == "bullet":
        # Use Unicode bullet character (U+2022) followed by a tab to align with the text column.
        _result = _unichr(0x2022) + u"\t"
      elif _para.list_style != "none":
        _num = self._get_list_number(_para_index)
        if _para.list_style == "dec":
          _result = _unicode(_num) + u".\t"
        elif _para.list_style in ("lcltr", "ucltr"):
          # Convert positive integer to base-26 spreadsheet-style letters (a..z, aa..zz).
          _chars = []
          _val = _num
          while _val > 0:
            _val -= 1
            _chars.append(chr(ord("a") + (_val % 26)))
            _val //= 26
          _label = u"".join(reversed(_chars))
          if _para.list_style == "ucltr":
            _label = _label.upper()
          _result = _label + u".\t"
        elif _para.list_style in ("lcrm", "ucrm"):
          # Convert positive integer to standard subtractive Roman numerals.
          _numerals = [
            (1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
            (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
            (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")
          ]
          _val = _num
          _parts = []
          for _arabic, _roman in _numerals:
            while _val >= _arabic:
              _parts.append(_roman)
              _val -= _arabic
          _label = u"".join(_parts)
          if _para.list_style == "ucrm":
            _label = _label.upper()
          _result = _label + u".\t"
    return _result

  def _get_list_number(self, _para_index):
    # Compute the 1-based sequence number for _para_index within its contiguous list block.
    _result = 1
    if 0 <= _para_index < len(self.paragraphs):
      _target_style = self.paragraphs[_para_index].list_style
      if _target_style not in ("none", "bullet"):
        # Walk backward through adjacent paragraphs sharing the same ordered list style.
        _first_index = _para_index
        while _first_index > 0 and self.paragraphs[_first_index - 1].list_style == _target_style:
          _first_index -= 1
        # Add the paragraph's offset within the block to the block's starting number.
        _base_start = max(1, self.paragraphs[_first_index].list_start)
        _result = _base_start + (_para_index - _first_index)
    return _result

  def _insert_text(self, _para_index, _char_offset, _text, _style_run=None):
    # Insert Unicode text (including newlines) into the model and return the new (para, offset) cursor.
    if not isinstance(_text, _unicode):
      _text = _text.decode("utf-8", errors="replace")  # Decode raw UTF-8 bytes to Unicode.
    _current_para = max(0, min(_para_index, len(self.paragraphs) - 1))  # Clamp target paragraph index to valid bounds.
    _para = self.paragraphs[_current_para]  # Fetch active paragraph at insertion point.
    _current_offset = max(0, min(_char_offset, _para._length()))  # Clamp character offset within paragraph length.
    _lines = _text.split(u"\n")  # Split incoming text into paragraph segments on newlines.
    for _line_index, _segment in enumerate(_lines):
      _para = self.paragraphs[_current_para]  # Refresh active paragraph reference for current segment.
      if len(_segment) > 0:
        # Split the target run at _current_offset and insert the newly styled text segment.
        _template = _style_run if _style_run is not None else self._style_at(_current_para, _current_offset)  # Choose run style.
        _new_run = _template._clone(_segment)  # Create styled run containing the inserted segment.
        _updated_runs = []  # Accumulate rebuilt run list for this paragraph.
        _pos = 0  # Track cumulative character offset across existing runs.
        _inserted = False  # Track whether _new_run has been spliced into _updated_runs.
        for _run in _para.runs:
          _run_end = _pos + len(_run.text)  # Compute end offset of current run.
          if not _inserted and _current_offset <= _run_end:
            _split_at = _current_offset - _pos  # Compute relative split index inside current run.
            if _split_at > 0:
              _updated_runs.append(_run._clone(_run.text[:_split_at]))  # Retain leading slice before insertion point.
            _updated_runs.append(_new_run)  # Insert newly styled text segment.
            if _split_at < len(_run.text):
              _updated_runs.append(_run._clone(_run.text[_split_at:]))  # Retain trailing slice after insertion point.
            _inserted = True  # Mark insertion completed so remaining runs copy verbatim.
          else:
            _updated_runs.append(_run)  # Keep unaffected run intact.
          _pos = _run_end  # Advance offset to the start of the next run.
        if not _inserted:
          _updated_runs.append(_new_run)  # Append segment when inserting at the end of the paragraph.
        _para.runs = _updated_runs  # Replace paragraph runs with spliced list.
        _para._normalize()  # Merge adjacent runs with identical styling.
        _current_offset += len(_segment)  # Advance caret offset past inserted text.
      if _line_index < len(_lines) - 1:
        # Split the current paragraph at _current_offset to create a new paragraph below it.
        _left_runs = []  # Collect runs remaining on the upper paragraph.
        _right_runs = []  # Collect runs moving to the newly created lower paragraph.
        _pos = 0  # Track cumulative character offset across runs during split.
        for _run in _para.runs:
          _run_end = _pos + len(_run.text)  # Compute end offset of current run.
          if _run_end <= _current_offset:
            _left_runs.append(_run)  # Keep run completely before split point on upper paragraph.
          elif _pos >= _current_offset:
            _right_runs.append(_run)  # Move run completely after split point to lower paragraph.
          else:
            _cut = _current_offset - _pos  # Compute relative split index within spanning run.
            _left_runs.append(_run._clone(_run.text[:_cut]))  # Keep leading slice on upper paragraph.
            _right_runs.append(_run._clone(_run.text[_cut:]))  # Move trailing slice to lower paragraph.
          _pos = _run_end  # Advance offset to next run.
        _para.runs = _left_runs  # Update upper paragraph with left-hand runs.
        _para._normalize()  # Merge adjacent runs on upper paragraph.
        # Exit list mode in place when pressing Enter on an empty list paragraph.
        if _para.list_style != "none" and len(_left_runs) == 0 and len(_right_runs) == 0:
          _para.list_style = "none"  # Clear list bullet or numbering on empty item.
          _para.list_start = 1  # Reset list start sequence number.
          _para.list_marker_style = None  # Clear explicit list marker style on exit.
          _para.style_name = None  # Detach named style when manually exiting list mode.
          _current_offset = 0  # Keep caret at start of cleared paragraph.
        else:
          _was_empty = (len(_left_runs) == 0 and len(_right_runs) == 0)  # True when pressing Enter on an empty line.
          _next_style_name = _para.style_name  # Default following style to the current paragraph's style.
          _next_props = None  # Hold target style property dictionary when transitioning to a different style.
          if _was_empty and _para.style_name is not None and _para.style_name != DEFAULT_STYLE:
            _next_style_name = DEFAULT_STYLE  # Do not carry a pinned style onto a new line after an empty paragraph.
          elif _para.style_name:
            for _entry_name, _entry_props in self.styles:
              if _entry_name == _para.style_name:
                _next_style_name = _entry_props.get("next_style", _para.style_name)  # Read configured next_style.
          if _next_style_name and _next_style_name != _para.style_name:
            for _entry_name, _entry_props in self.styles:
              if _entry_name == _next_style_name:
                _next_props = _entry_props  # Fetch geometry and spacing properties for the target next_style.
          _inherited_marker = getattr(_para, "list_marker_style", None)  # Carry explicit marker style onto next list line.
          if _next_props is not None:
            _new_para = _paragraph(
              _align=_next_props.get("align", "left"),
              _list_style=_next_props.get("list_style", "none"),
              _list_start=1,
              _runs=_right_runs,
              _left_indent=_next_props.get("left_indent", 0),
              _first_indent=_next_props.get("first_indent", 0),
              _extra_rtf=_para.extra_rtf,
              _space_before=_next_props.get("space_before", 0),
              _space_after=_next_props.get("space_after", 0),
              _line_spacing=_next_props.get("line_spacing", 240),
              _right_indent=_next_props.get("right_indent", 0),
              _page_break_before=False,
              _keep=_para.keep,
              _keep_next=_next_props.get("keep_next", False),
              _tab_stops=list(_next_props.get("tab_stops", [])),
              _style_name=_next_style_name,
              _list_marker_style=_inherited_marker if _next_props.get("list_style", "none") != "none" else None
            )  # Create new paragraph styled with the resolved next_style properties.
          else:
            _new_para = _paragraph(
              _para.align, _para.list_style, 1, _right_runs,
              _para.left_indent, _para.first_indent, _para.extra_rtf,
              _para.space_before, _para.space_after, _para.line_spacing,
              _para.right_indent, False, _para.keep, _para.keep_next,
              list(_para.tab_stops), _next_style_name, _inherited_marker
            )  # Inherit paragraph geometry, spacing, tab stops, marker style, and style on Enter.
          _new_para._normalize()  # Merge adjacent runs on new paragraph.
          self.paragraphs.insert(_current_para + 1, _new_para)  # Insert new paragraph immediately below current one.
          _current_para += 1  # Move active paragraph index to new paragraph.
          _current_offset = 0  # Place caret at start of new paragraph.

    self.modified = True  # Flag document as modified.
    _result = (_current_para, _current_offset)
    return _result

#   def _insert_text(self, _para_index, _char_offset, _text, _style_run=None):
#     #  Insert Unicode text (including newlines) into the model and return the new (para, offset) cursor.
#     if not isinstance(_text, _unicode):
#       _text = _text.decode("utf-8", errors="replace")  # Decode raw UTF-8 bytes to Unicode.
#     _current_para = max(0, min(_para_index, len(self.paragraphs) - 1))  # Clamp target paragraph index to valid bounds.
#     _para = self.paragraphs[_current_para]  # Fetch active paragraph at insertion point.
#     _current_offset = max(0, min(_char_offset, _para._length()))  # Clamp character offset within paragraph length.
#     _lines = _text.split(u"\n")  # Split incoming text into paragraph segments on newlines.
#     for _line_index, _segment in enumerate(_lines):
#       _para = self.paragraphs[_current_para]  # Refresh active paragraph reference for current segment.
#       if len(_segment) > 0:
#         # Split the target run at _current_offset and insert the newly styled text segment.
#         _template = _style_run if _style_run is not None else self._style_at(_current_para, _current_offset)  # Choose run style.
#         _new_run = _template._clone(_segment)  # Create styled run containing the inserted segment.
#         _updated_runs = []  # Accumulate rebuilt run list for this paragraph.
#         _pos = 0  # Track cumulative character offset across existing runs.
#         _inserted = False  # Track whether _new_run has been spliced into _updated_runs.
#         for _run in _para.runs:
#           _run_end = _pos + len(_run.text)  # Compute end offset of current run.
#           if not _inserted and _current_offset <= _run_end:
#             _split_at = _current_offset - _pos  # Compute relative split index inside current run.
#             if _split_at > 0:
#               _updated_runs.append(_run._clone(_run.text[:_split_at]))  # Retain leading slice before insertion point.
#             _updated_runs.append(_new_run)  # Insert newly styled text segment.
#             if _split_at < len(_run.text):
#               _updated_runs.append(_run._clone(_run.text[_split_at:]))  # Retain trailing slice after insertion point.
#             _inserted = True  # Mark insertion completed so remaining runs copy verbatim.
#           else:
#             _updated_runs.append(_run)  # Keep unaffected run intact.
#           _pos = _run_end  # Advance offset to the start of the next run.
#         if not _inserted:
#           _updated_runs.append(_new_run)  # Append segment when inserting at the end of the paragraph.
#         _para.runs = _updated_runs  # Replace paragraph runs with spliced list.
#         _para._normalize()  # Merge adjacent runs with identical styling.
#         _current_offset += len(_segment)  # Advance caret offset past inserted text.
#       if _line_index < len(_lines) - 1:
#         # Split the current paragraph at _current_offset to create a new paragraph below it.
#         _left_runs = []  # Collect runs remaining on the upper paragraph.
#         _right_runs = []  # Collect runs moving to the newly created lower paragraph.
#         _pos = 0  # Track cumulative character offset across runs during split.
#         for _run in _para.runs:
#           _run_end = _pos + len(_run.text)  # Compute end offset of current run.
#           if _run_end <= _current_offset:
#             _left_runs.append(_run)  # Keep run completely before split point on upper paragraph.
#           elif _pos >= _current_offset:
#             _right_runs.append(_run)  # Move run completely after split point to lower paragraph.
#           else:
#             _cut = _current_offset - _pos  # Compute relative split index within spanning run.
#             _left_runs.append(_run._clone(_run.text[:_cut]))  # Keep leading slice on upper paragraph.
#             _right_runs.append(_run._clone(_run.text[_cut:]))  # Move trailing slice to lower paragraph.
#           _pos = _run_end  # Advance offset to next run.
#         _para.runs = _left_runs  # Update upper paragraph with left-hand runs.
#         _para._normalize()  # Merge adjacent runs on upper paragraph.
#         # Exit list mode in place when pressing Enter on an empty list paragraph.
#         if _para.list_style != "none" and len(_left_runs) == 0 and len(_right_runs) == 0:
#           _para.list_style = "none"  # Clear list bullet or numbering on empty item.
#           _para.list_start = 1  # Reset list start sequence number.
#           _para.style_name = None  # Detach named style when manually exiting list mode.
#           _current_offset = 0  # Keep caret at start of cleared paragraph.
#         else:
#           _next_style_name = _para.style_name  # Default following style to the current paragraph's style.
#           _next_props = None  # Hold target style property dictionary when transitioning to a different style.
#           if _para.style_name:
#             for _entry_name, _entry_props in self.styles:
#               if _entry_name == _para.style_name:
#                 _next_style_name = _entry_props.get("next_style", _para.style_name)  # Read configured next_style.
#             if _next_style_name != _para.style_name:
#               for _entry_name, _entry_props in self.styles:
#                 if _entry_name == _next_style_name:
#                   _next_props = _entry_props  # Fetch geometry and spacing properties for the target next_style.
#           if _next_props is not None:
#             _new_para = _paragraph(
#               _align=_next_props.get("align", "left"),
#               _list_style=_next_props.get("list_style", "none"),
#               _list_start=1,
#               _runs=_right_runs,
#               _left_indent=_next_props.get("left_indent", 0),
#               _first_indent=_next_props.get("first_indent", 0),
#               _extra_rtf=_para.extra_rtf,
#               _space_before=_next_props.get("space_before", 0),
#               _space_after=_next_props.get("space_after", 0),
#               _line_spacing=_next_props.get("line_spacing", 240),
#               _right_indent=_next_props.get("right_indent", 0),
#               _page_break_before=False,
#               _keep=_para.keep,
#               _keep_next=_next_props.get("keep_next", False),
#               _tab_stops=list(_next_props.get("tab_stops", [])),
#               _style_name=_next_style_name
#             )  # Create new paragraph styled with the resolved next_style properties.
#           else:
#             _new_para = _paragraph(
#               _para.align, _para.list_style, 1, _right_runs,
#               _para.left_indent, _para.first_indent, _para.extra_rtf,
#               _para.space_before, _para.space_after, _para.line_spacing,
#               _para.right_indent, False, _para.keep, _para.keep_next,
#               list(_para.tab_stops), _next_style_name
#             )  # Inherit paragraph geometry, spacing, tab stops, and style on Enter (resetting page_break_before).
#           _new_para._normalize()  # Merge adjacent runs on new paragraph.
#           self.paragraphs.insert(_current_para + 1, _new_para)  # Insert new paragraph immediately below current one.
#           _current_para += 1  # Move active paragraph index to new paragraph.
#           _current_offset = 0  # Place caret at start of new paragraph.

#     self.modified = True  # Flag document as modified.
#     _result = (_current_para, _current_offset)
#     return _result

#   def _insert_text(self, _para_index, _char_offset, _text, _style_run=None):
#     # Insert Unicode text (including newlines) into the model and return the new (para, offset) cursor.
#     if not isinstance(_text, _unicode):
#       _text = _text.decode("utf-8", errors="replace")  # Decode raw UTF-8 bytes to Unicode.
#     _current_para = max(0, min(_para_index, len(self.paragraphs) - 1))  # Clamp target paragraph index to valid bounds.
#     _para = self.paragraphs[_current_para]  # Fetch active paragraph at insertion point.
#     _current_offset = max(0, min(_char_offset, _para._length()))  # Clamp character offset within paragraph length.
#     _lines = _text.split(u"\n")  # Split incoming text into paragraph segments on newlines.
#     for _line_index, _segment in enumerate(_lines):
#       _para = self.paragraphs[_current_para]  # Refresh active paragraph reference for current segment.
#       if len(_segment) > 0:
#         # Split the target run at _current_offset and insert the newly styled text segment.
#         _template = _style_run if _style_run is not None else self._style_at(_current_para, _current_offset)  # Choose run style.
#         _new_run = _template._clone(_segment)  # Create styled run containing the inserted segment.
#         _updated_runs = []  # Accumulate rebuilt run list for this paragraph.
#         _pos = 0  # Track cumulative character offset across existing runs.
#         _inserted = False  # Track whether _new_run has been spliced into _updated_runs.
#         for _run in _para.runs:
#           _run_end = _pos + len(_run.text)  # Compute end offset of current run.
#           if not _inserted and _current_offset <= _run_end:
#             _split_at = _current_offset - _pos  # Compute relative split index inside current run.
#             if _split_at > 0:
#               _updated_runs.append(_run._clone(_run.text[:_split_at]))  # Retain leading slice before insertion point.
#             _updated_runs.append(_new_run)  # Insert newly styled text segment.
#             if _split_at < len(_run.text):
#               _updated_runs.append(_run._clone(_run.text[_split_at:]))  # Retain trailing slice after insertion point.
#             _inserted = True  # Mark insertion completed so remaining runs copy verbatim.
#           else:
#             _updated_runs.append(_run)  # Keep unaffected run intact.
#           _pos = _run_end  # Advance offset to the start of the next run.
#         if not _inserted:
#           _updated_runs.append(_new_run)  # Append segment when inserting at the end of the paragraph.
#         _para.runs = _updated_runs  # Replace paragraph runs with spliced list.
#         _para._normalize()  # Merge adjacent runs with identical styling.
#         _current_offset += len(_segment)  # Advance caret offset past inserted text.
#       if _line_index < len(_lines) - 1:
#         # Split the current paragraph at _current_offset to create a new paragraph below it.
#         _left_runs = []  # Collect runs remaining on the upper paragraph.
#         _right_runs = []  # Collect runs moving to the newly created lower paragraph.
#         _pos = 0  # Track cumulative character offset across runs during split.
#         for _run in _para.runs:
#           _run_end = _pos + len(_run.text)  # Compute end offset of current run.
#           if _run_end <= _current_offset:
#             _left_runs.append(_run)  # Keep run completely before split point on upper paragraph.
#           elif _pos >= _current_offset:
#             _right_runs.append(_run)  # Move run completely after split point to lower paragraph.
#           else:
#             _cut = _current_offset - _pos  # Compute relative split index within spanning run.
#             _left_runs.append(_run._clone(_run.text[:_cut]))  # Keep leading slice on upper paragraph.
#             _right_runs.append(_run._clone(_run.text[_cut:]))  # Move trailing slice to lower paragraph.
#           _pos = _run_end  # Advance offset to next run.
#         _para.runs = _left_runs  # Update upper paragraph with left-hand runs.
#         _para._normalize()  # Merge adjacent runs on upper paragraph.
#         # Exit list mode in place when pressing Enter on an empty list paragraph.
#         if _para.list_style != "none" and len(_left_runs) == 0 and len(_right_runs) == 0:
#           _para.list_style = "none"  # Clear list bullet or numbering on empty item.
#           _para.list_start = 1  # Reset list start sequence number.
#           _para.style_name = None  # Detach named style when manually exiting list mode.
#           _current_offset = 0  # Keep caret at start of cleared paragraph.
#         else:
#           _new_para = _paragraph(
#             _para.align, _para.list_style, 1, _right_runs,
#             _para.left_indent, _para.first_indent, _para.extra_rtf,
#             _para.space_before, _para.space_after, _para.line_spacing,
#             _para.right_indent, False, _para.keep, _para.keep_next,
#             list(_para.tab_stops), _para.style_name
#           )  # Inherit paragraph geometry, spacing, tab stops, and style on Enter (resetting page_break_before).
#           _new_para._normalize()  # Merge adjacent runs on new paragraph.
#           self.paragraphs.insert(_current_para + 1, _new_para)  # Insert new paragraph immediately below current one.
#           _current_para += 1  # Move active paragraph index to new paragraph.
#           _current_offset = 0  # Place caret at start of new paragraph.
#
#     self.modified = True  # Flag document as modified.
#     _result = (_current_para, _current_offset)
#     return _result

  def _push_undo(self, _cursor_pos=(0, 0), _coalesce_key=None):
    # Save paragraphs, page geometry, active styles, and cursor position, coalescing matching edit groups.
    _should_push = True  # Default to recording a new undo snapshot unless coalesced.
    _last_key = getattr(self, "_last_undo_key", None)  # Read previous coalescing group key.
    if (
      _coalesce_key is not None
      and _coalesce_key == _last_key
      and len(self._undo_stack) > 0
    ):
      _should_push = False  # Merge contiguous typing or deletion into the existing top undo entry.
    if _should_push:
      _cloned_styles = [
        (_s_name, dict(_s_props, tab_stops=list(_s_props.get("tab_stops", []))))
        for (_s_name, _s_props) in self.styles
      ]  # Snapshot style table and nested tab_stops lists so style edits are undoable.
      _page_geom = (
        self.paper_width, self.paper_height,
        self.margin_left, self.margin_right,
        self.margin_top, self.margin_bottom,
        self.extra_header_rtf,
        self.default_font, self.default_size,
        _cloned_styles
      )  # Pack page geometry, defaults, and cloned styles into snapshot state tuple.
      self._undo_stack.append((self._clone_paragraphs(), _page_geom, _cursor_pos))  # Push snapshot onto undo stack.
      if len(self._undo_stack) > 100:
        del self._undo_stack[0]  # Cap undo history at 100 entries to bound memory usage.
    self._last_undo_key = _coalesce_key  # Update active coalescing group key for subsequent edits.
    self._redo_stack = []  # Clear redo history whenever a new edit occurs.
    _result = None
    return _result

  def _redo(self, _current_cursor=(0, 0)):
    # Re-apply the most recently undone snapshot (including page geometry and styles) from _redo_stack.
    _result = None  # Default return value when redo stack is empty.
    self._last_undo_key = None  # Break word-coalescing across redo boundaries.
    if self._redo_stack:
      _cloned_styles = [
        (_s_name, dict(_s_props, tab_stops=list(_s_props.get("tab_stops", []))))
        for (_s_name, _s_props) in self.styles
      ]  # Snapshot current styles so undo can revert the redo step.
      _current_geom = (
        self.paper_width, self.paper_height,
        self.margin_left, self.margin_right,
        self.margin_top, self.margin_bottom,
        self.extra_header_rtf,
        self.default_font, self.default_size,
        _cloned_styles
      )  # Pack current page geometry, defaults, and styles for the undo stack.
      self._undo_stack.append((self._clone_paragraphs(), _current_geom, _current_cursor))  # Push current state to undo.
      _paras, _page_geom, _pos = self._redo_stack.pop()  # Pop most recent redo snapshot.
      self.paragraphs = _paras  # Restore paragraphs from redo snapshot.
      (
        self.paper_width, self.paper_height,
        self.margin_left, self.margin_right,
        self.margin_top, self.margin_bottom,
        self.extra_header_rtf,
        self.default_font, self.default_size,
        _restored_styles
      ) = _page_geom  # Unpack page geometry, defaults, and cloned styles.
      self.styles = [
        (_s_name, dict(_s_props, tab_stops=list(_s_props.get("tab_stops", []))))
        for (_s_name, _s_props) in _restored_styles
      ]  # Restore active style definitions onto the model.
      self.modified = True  # Flag document as modified after redo.
      _result = _pos  # Return saved cursor coordinates for view sync.
    return _result

  def _style_at(self, _para_index, _char_offset):
    # Return an empty _text_run template matching the active character style at _char_offset.
    _result = _text_run(u"", self.default_font, self.default_size)
    if 0 <= _para_index < len(self.paragraphs):
      _para = self.paragraphs[_para_index]
      if not _para.runs:
        _para_style = getattr(_para, "style_name", None)
        _lookup_style = _para_style if (_para_style and _para_style != DEFAULT_STYLE) else None
        _named_props = None
        if _lookup_style is not None:
          for _entry_name, _entry_props in self.styles:
            if _entry_name == _lookup_style:
              _named_props = _entry_props
        if _named_props is not None:
          _result = _text_run(
            u"",
            _named_props.get("font", self.default_font),
            _named_props.get("size", self.default_size),
            bool(_named_props.get("bold", False)),
            bool(_named_props.get("italic", False)),
            bool(_named_props.get("underline", False)),
            _named_props.get("rgba", None),
            "normal", "", False,
            bool(_named_props.get("strike", False))  # Inherit strikethrough when typing into empty styled line.
          )
        else:
          # Inherit character style from the nearest preceding non-empty paragraph, or Normal defaults at top.
          _previous_index = _para_index - 1
          while _previous_index >= 0 and not self.paragraphs[_previous_index].runs:
            _previous_index -= 1
          if _previous_index >= 0:
            _result = self.paragraphs[_previous_index].runs[-1]._clone(u"")
          else:
            for _entry_name, _entry_props in self.styles:
              if _entry_name == DEFAULT_STYLE:
                _result = _text_run(
                  u"",
                  _entry_props.get("font", self.default_font),
                  _entry_props.get("size", self.default_size),
                  bool(_entry_props.get("bold", False)),
                  bool(_entry_props.get("italic", False)),
                  bool(_entry_props.get("underline", False)),
                  _entry_props.get("rgba", None),
                  "normal", "", False,
                  bool(_entry_props.get("strike", False))
                )
      else:
        _cursor = 0
        _chosen = _para.runs[-1]
        _found = False
        for _run in _para.runs:
          _end = _cursor + len(_run.text)
          if not _found and _char_offset < _end:
            _chosen = _run
            _found = True
          _cursor = _end
        _result = _chosen._clone(u"")
    return _result

  def _undo(self, _current_cursor=(0, 0)):
    # Restore the previous snapshot (including page geometry and styles) from _undo_stack and break coalescing.
    _result = None  # Default return value when undo stack is empty.
    self._last_undo_key = None  # Break word-coalescing across undo boundaries.
    if self._undo_stack:
      _cloned_styles = [
        (_s_name, dict(_s_props, tab_stops=list(_s_props.get("tab_stops", []))))
        for (_s_name, _s_props) in self.styles
      ]  # Snapshot current styles so redo can re-apply the undone state.
      _current_geom = (
        self.paper_width, self.paper_height,
        self.margin_left, self.margin_right,
        self.margin_top, self.margin_bottom,
        self.extra_header_rtf,
        self.default_font, self.default_size,
        _cloned_styles
      )  # Pack current page geometry, defaults, and styles for the redo stack.
      self._redo_stack.append((self._clone_paragraphs(), _current_geom, _current_cursor))  # Push current state to redo.
      _paras, _page_geom, _pos = self._undo_stack.pop()  # Pop previous snapshot from undo stack.
      self.paragraphs = _paras  # Restore paragraphs from undo snapshot.
      (
        self.paper_width, self.paper_height,
        self.margin_left, self.margin_right,
        self.margin_top, self.margin_bottom,
        self.extra_header_rtf,
        self.default_font, self.default_size,
        _restored_styles
      ) = _page_geom  # Unpack page geometry, defaults, and cloned styles.
      self.styles = [
        (_s_name, dict(_s_props, tab_stops=list(_s_props.get("tab_stops", []))))
        for (_s_name, _s_props) in _restored_styles
      ]  # Restore active style definitions onto the model.
      self.modified = True  # Flag document as modified after undo.
      _result = _pos  # Return saved cursor coordinates for view sync.
    return _result


class _page_text_view(Gtk.TextView):
  # Gtk.TextView subclass that enforces an exact sheet width so shrinking paper sizes re-wraps text.

  def __init__(self):
    super(_page_text_view, self).__init__()
    self._sheet_width = PAGE_WIDTH

  def _set_sheet_width(self, _width):
    # Store the target sheet width in pixels and trigger an immediate GTK layout pass.
    self._sheet_width = max(200, int(_width))
    self.queue_resize()

  def do_get_preferred_width(self):
    # Report identical minimum and natural width so parent containers never expand or refuse to shrink.
    _result = (self._sheet_width, self._sheet_width)
    return _result


class _document_window(Gtk.Window):
  # Main application window hosting the menus, two toolbars, page view, and model sync.

  def __init__(self, _filename=None):
    super(_document_window, self).__init__(title=NAME)
    self.set_default_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)  # Set initial window width and height.
    self.set_position(Gtk.WindowPosition.CENTER)  # Center window on the screen at startup.

    self._current_file = _filename  # Path of the active document, or None if untitled.
    self._syncing_view = False  # True while _sync_view_from_model rebuilds Gtk.TextBuffer.
    self._updating_toolbar = False  # True while programmatic UI updates run on toolbar widgets.
    self._tag_cache = {}  # Pool of reusable Gtk.TextTag instances keyed by style tuple.
    self._para_line_map = []  # List of (buffer_line_start, marker_char_len) per paragraph.
    self._pending_style = None  # Active _text_run template when typing at a collapsed caret.
    self._pending_style_is_named = False
    self._last_search = ""  # Most recent search query string used in Find dialog.

    # Extract default font family and point size from DEFAULT_FONT for the model.
    _base_font = DEFAULT_FONT
    _base_size = float(DEFAULT_FONT_SIZE)
    if _base_size <= 0.0:
      _base_size = 11.0
    self._model = _document_model(_base_font, _base_size)  # Initialize structured document model.

    self._apply_css()  # Apply WordPad-inspired desk backdrop and page sheet styling.

    # Register window accelerator group so Ctrl+Z / Ctrl+Y and Edit shortcuts trigger menu items.
    self._accel_group = Gtk.AccelGroup()
    self.add_accel_group(self._accel_group)

    # Top-level vertical container holding menubar, two toolbars, ruler bar, and scrolled page.
    _vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
    self.add(_vbox)

    self._menubar = self._create_menubar()  # Build application menu bar.
    _vbox.pack_start(self._menubar, False, False, 0)

    self._toolbar = self._create_toolbar()  # Build standard file/edit toolbar.
    _vbox.pack_start(self._toolbar, False, False, 0)

    self._format_toolbar = self._create_format_toolbar()  # Build character/paragraph formatting toolbar.
    _vbox.pack_start(self._format_toolbar, False, False, 0)

    # Interactive horizontal ruler and tab-stop bar placed directly below the formatting toolbar.
    self._ruler_tab_align = "left"
    self._ruler_drag = None
    self._ruler_bar = Gtk.DrawingArea()
    self._ruler_bar.set_size_request(-1, 26)
    self._ruler_bar.add_events(
      Gdk.EventMask.BUTTON_PRESS_MASK
      | Gdk.EventMask.BUTTON_RELEASE_MASK
      | Gdk.EventMask.POINTER_MOTION_MASK
    )
    self._ruler_bar.connect("draw", self._draw_ruler_bar)
    self._ruler_bar.connect("button-press-event", self._on_ruler_press)
    self._ruler_bar.connect("motion-notify-event", self._on_ruler_motion)
    self._ruler_bar.connect("button-release-event", self._on_ruler_release)
    _vbox.pack_start(self._ruler_bar, False, False, 0)

    # Bind Ctrl+B, Ctrl+I, and Ctrl+U directly to the formatting toggle buttons.
    for _accel, _toggle_button in [
      ("<Control>b", self._button_bold),
      ("<Control>i", self._button_italic),
      ("<Control>u", self._button_underline)
    ]:
      _key, _mods = Gtk.accelerator_parse(_accel)
      self._accel_group.connect(
        _key, _mods, Gtk.AccelFlags.VISIBLE,
        lambda _group, _acceleratable, _keyval, _mod, _btn=_toggle_button: (
          _btn.set_active(not _btn.get_active()), True
        )[1]
      )  # Toggle bold, italic, or underline toolbar buttons from keyboard shortcuts.

    # Bind Ctrl+= (Subscript) and Ctrl+Shift+= (Superscript) directly to _toggle_script.
    for _accel, _script_mode in [
      ("<Control>equal", "sub"),
      ("<Control><Shift>equal", "super"),
      ("<Control><Shift>plus", "super")
    ]:
      _key, _mods = Gtk.accelerator_parse(_accel)
      self._accel_group.connect(
        _key, _mods, Gtk.AccelFlags.VISIBLE,
        lambda _group, _acceleratable, _keyval, _mod, _mode=_script_mode: (
          self._toggle_script(_mode, getattr(self._active_style(), "script", "normal") != _mode), True
        )[1]
      )  # Toggle subscript or superscript directly without toolbar buttons.

    _key, _mods = Gtk.accelerator_parse("<Control><Shift>X")
    self._accel_group.connect(
      _key, _mods, Gtk.AccelFlags.VISIBLE,
      lambda _group, _acceleratable, _keyval, _mod: (
        self._toggle_char_attr("strike", not getattr(self._active_style(), "strike", False)), True
      )[1]
    )  # Toggle strikethrough via Ctrl+Shift+X.

    _key, _mods = Gtk.accelerator_parse("<Control><Shift>H")
    self._accel_group.connect(
      _key, _mods, Gtk.AccelFlags.VISIBLE,
      lambda _group, _acceleratable, _keyval, _mod: (
        self._toggle_char_attr("hidden", not getattr(self._active_style(), "hidden", False)), True
      )[1]
    )  # Toggle hidden text via Ctrl+Shift+H.

    _key, _mods = Gtk.accelerator_parse("<Control>space")  # Parse Ctrl+Space shortcut for clearing character formatting.
    self._accel_group.connect(
      _key, _mods, Gtk.AccelFlags.VISIBLE,
      lambda _group, _acceleratable, _keyval, _mod: (
        self._clear_character_formatting(), True
      )[1]
    )  # Reset direct character formatting back to active paragraph style via Ctrl+Space.

    # Scrolled container with dark grey WordPad-style desk backdrop around the white page.
    self._scrolled = Gtk.ScrolledWindow()
    self._scrolled.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
    self._scrolled.get_style_context().add_class("desk-backdrop")
    _vbox.pack_start(self._scrolled, True, True, 0)

    # Keep the horizontal ruler aligned when scrolling horizontally or resizing the page box.
    _hadjust = self._scrolled.get_hadjustment()
    if _hadjust is not None:
      _hadjust.connect("value-changed", lambda _adj: self._ruler_bar.queue_draw())

    # Center the fixed-width white paper sheet inside the grey desk backdrop.
    self._page_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
    self._page_box.set_halign(Gtk.Align.CENTER)
    self._page_box.set_margin_top(20)
    self._page_box.set_margin_bottom(20)
    self._page_box.set_margin_start(20)
    self._page_box.set_margin_end(20)

    # Create the document _page_text_view styled as a physical sheet of paper.
    self._textview = _page_text_view()
    self._textview.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
    self._textview.set_size_request(PAGE_WIDTH, PAGE_HEIGHT)
    self._textview.set_left_margin(LEFT_MARGIN)
    self._textview.set_right_margin(RIGHT_MARGIN)
    self._textview.set_top_margin(TOP_MARGIN)
    self._textview.set_bottom_margin(BOTTOM_MARGIN)
    self._textview.get_style_context().add_class("document-page")

    self._buffer = self._textview.get_buffer()  # Retrieve underlying Gtk.TextBuffer.
    self._setup_tags()  # Register static alignment, list, and inline formatting tags.
    self._init_spellcheck()  # Attach GtkSpell checker if available on the system.

    # Connect buffer mutation and caret movement signals to synchronize with _document_model.
    self._buffer.connect("begin-user-action", self._on_buffer_begin_user_action)
    self._buffer.connect("end-user-action", self._on_buffer_end_user_action)
    self._buffer.connect("insert-text", self._on_buffer_insert_text)
    self._buffer.connect("delete-range", self._on_buffer_delete_range)
    self._buffer.connect("mark-set", self._on_buffer_mark_set)
    self._textview.connect("key-press-event", self._on_textview_key_press)
    self._textview.connect("populate-popup", self._on_context_popup)
    self._textview.connect(
      "cut-clipboard",
      lambda _widget: (_widget.stop_emission_by_name("cut-clipboard"), self._on_cut(_widget))
    )  # Route clipboard cut through the structured document model.
    self._textview.connect(
      "copy-clipboard",
      lambda _widget: (_widget.stop_emission_by_name("copy-clipboard"), self._on_copy(_widget))
    )  # Route clipboard copy through the structured document model.
    self._textview.connect(
      "paste-clipboard",
      lambda _widget: (_widget.stop_emission_by_name("paste-clipboard"), self._on_paste(_widget))
    )  # Route clipboard paste through the structured document model.

    self._page_box.pack_start(self._textview, False, False, 0)
    self._scrolled.add(self._page_box)

    self.connect("delete-event", self._on_window_delete)  # Prompt before closing a modified document.

    # Render the initial empty document and load any file passed on the command line.
    self._sync_view_from_model((0, 0), (0, 0))
    if self._current_file is not None:
      if os.path.exists(self._current_file):
        self._load_file(self._current_file)  # Load existing file passed via CLI argument.
      else:
        self._model.modified = False  # Keep pre-assigned filename for new file without touching disk.
    self._update_title()  # Set window title with filename and modified indicator.
    self._textview.grab_focus()  # Set keyboard focus to the text view.
    return

  def _active_style(self):
    # Return the pending typing style, selected list marker style, or character style under the active caret.
    if self._pending_style is not None:
      _result = self._pending_style._clone(u"")
    else:
      _marker_paras, _has_text = self._get_selected_marker_paragraphs()
      if _marker_paras and not _has_text:
        _first_idx = _marker_paras[0]
        _para = self._model.paragraphs[_first_idx]
        if getattr(_para, "list_marker_style", None) is not None:
          _result = _para.list_marker_style._clone(u"")
        elif len(_para.runs) > 0:
          _result = _para.runs[0]._clone(u"")
        else:
          _result = self._model._style_at(_first_idx, 0)
      else:
        _start_pos, _ = self._get_model_selection()
        _result = self._model._style_at(*_start_pos)
    return _result

  def _add_file_filters(self, _dialog):
    # Attach Rich Text (*.rtf) and All Files (*) filters and select Rich Text by default.
    _rtf_filter = Gtk.FileFilter()
    _rtf_filter.set_name("Rich Text (*.rtf)")
    _rtf_filter.add_pattern("*.rtf")
    _rtf_filter.add_pattern("*.RTF")
    _dialog.add_filter(_rtf_filter)

    _all_filter = Gtk.FileFilter()
    _all_filter.set_name("All Files (*)")
    _all_filter.add_pattern("*")
    _dialog.add_filter(_all_filter)

    _dialog.set_filter(_rtf_filter)
    _result = (_rtf_filter, _all_filter)
    return _result

  def _append_rtf_char(self, _char, _state):
    # Append a single decoded RTF character and preserved inline RTF tags to the active paragraph.
    _para = self._model.paragraphs[-1]  # Target the currently active paragraph in the model.
    _para.align = _state["align"]  # Sync paragraph alignment from active RTF state.
    if _para.list_style != "none":
      _para.left_indent = max(-720, int(_state.get("left_indent", 720)) - 720)
      _para.first_indent = int(_state.get("first_indent", -360)) + 360
    else:
      _para.left_indent = max(0, int(_state.get("left_indent", 0)))
      _para.first_indent = int(_state.get("first_indent", 0))
    _extra_tags = _state.get("extra_tags", {})  # Fetch any unrecognised inline RTF tags to preserve.
    _extra_parts = []
    for _tag_name in sorted(_extra_tags.keys()):
      _tag_param = _extra_tags[_tag_name]
      _extra_parts.append("\\" + _tag_name + (_tag_param if _tag_param is not None else ""))  # Rebuild tag string.
    _extra_rtf = "".join(_extra_parts)
    _run = _text_run(
      _char, _state["font"], _state["size"], _state["bold"],
      _state["italic"], _state["underline"], _state["rgba"], _state["script"],
      _extra_rtf, _state["strike"], _state["hidden"]  # Pass strikethrough and hidden flags on the run.
    )
    _para.runs.append(_run)  # Append single-character run to paragraph.
    _para._normalize()  # Merge with preceding run when all style attributes match.
    return

  def _apply_css(self):
    # Apply WordPad-inspired desk backdrop and crisp white page shadow styling.
    _css = b"""
    .desk-backdrop {
      background-color: #808080;
    }
    .document-page {
      background-color: #ffffff;
      color: #000000;
      border: none;
      box-shadow: 3px 3px 6px rgba(0, 0, 0, 0.4);
    }
    .document-page undershoot.left,
    .document-page undershoot.right,
    .document-page undershoot.top,
    .document-page undershoot.bottom {
      background: none;
    }
    """
    _provider = Gtk.CssProvider()
    _provider.load_from_data(_css)
    Gtk.StyleContext.add_provider_for_screen(
      Gdk.Screen.get_default(),
      _provider,
      Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
    )

  def _apply_page_geometry(self):
    # Resize the editor sheet and margins at 96 DPI only when paper size or margins change.
    _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to 96-DPI screen pixels.
    _sheet_width = max(200, int(round(float(self._model.paper_width) * _pixels_per_twip)))  # Sheet width in px.
    _sheet_height = max(200, int(round(float(self._model.paper_height) * _pixels_per_twip)))  # Sheet height in px.
    _left_pixels = max(0, int(round(float(self._model.margin_left) * _pixels_per_twip)))  # Left margin in px.
    _right_pixels = max(0, int(round(float(self._model.margin_right) * _pixels_per_twip)))  # Right margin in px.
    _top_pixels = max(0, int(round(float(self._model.margin_top) * _pixels_per_twip)))  # Top margin in px.
    _bottom_pixels = max(0, int(round(float(self._model.margin_bottom) * _pixels_per_twip)))  # Bottom margin in px.
    _geom_key = (_sheet_width, _sheet_height, _left_pixels, _right_pixels, _top_pixels, _bottom_pixels)
    if getattr(self, "_applied_geom", None) != _geom_key:
      self._applied_geom = _geom_key  # Cache applied geometry to skip redundant GTK layout passes.
      self._page_box.set_size_request(_sheet_width, -1)  # Set outer paper container width in pixels.
      self._textview._set_sheet_width(_sheet_width)  # Enforce exact sheet width on _page_text_view.
      self._textview.set_size_request(_sheet_width, _sheet_height)  # Set minimum paper sheet dimensions.
      self._textview.set_left_margin(_left_pixels)  # Apply sheet left margin in pixels.
      self._textview.set_right_margin(_right_pixels)  # Apply sheet right margin in pixels.
      self._textview.set_top_margin(_top_pixels)  # Apply sheet top margin in pixels.
      self._textview.set_bottom_margin(_bottom_pixels)  # Apply sheet bottom margin in pixels.
      self._textview.set_indent(0)  # Reset widget-level first-line indent before paragraph layout pass.
      self._textview.set_wrap_mode(Gtk.WrapMode.NONE)  # Toggle wrap mode to force Pango line re-measurement.
      self._textview.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)  # Restore word/character wrapping for the new width.
      self._textview.queue_resize()  # Queue layout recalculation on the text view.
      self._page_box.queue_resize()  # Queue layout recalculation on the centered page box.
    _result = (_sheet_width, _sheet_height)
    return _result

  def _apply_rtf_word(self, _word, _param, _state, _font_map, _color_map, _style_map=None, _ls_map=None):
    # Update active RTF parser state, page geometry, stylesheet/list index, tab stops, or emit paragraphs.
    _val = int(_param) if _param is not None else None  # Parse optional signed integer control parameter.
    if _word in ("par", "row"):
      _state["in_header"] = False  # Transition out of RTF header phase on paragraph or table-row end.
      _para_extra_parts = []  # Reconstruct preserved paragraph-level control words.
      _para_extra = _state.get("para_extra", {})  # Read preserved paragraph tags from active state.
      for _tag_name in sorted(_para_extra.keys()):
        _tag_param = _para_extra[_tag_name]  # Fetch optional parameter for preserved paragraph tag.
        _para_extra_parts.append("\\" + _tag_name + (_tag_param if _tag_param is not None else ""))
      self._model.paragraphs.append(
        _paragraph(
          _state["align"], "none", 1, [],
          max(0, _state["left_indent"]), _state["first_indent"], "".join(_para_extra_parts),
          max(0, _state.get("space_before", 0)), max(0, _state.get("space_after", 0)),
          max(240, _state.get("line_spacing", 240)), max(0, _state.get("right_indent", 0)),
          False, bool(_state.get("keep", False)), bool(_state.get("keep_next", False)),
          list(_state.get("tab_stops", [])), _state.get("style_name", None)
        )
      )  # Append a new paragraph inheriting active geometry, spacing, tab stops, and style.
    elif _word in ("tab", "cell"):
      _state["in_header"] = False  # Transition out of RTF header phase on tab or table-cell boundary.
      self._append_rtf_char(u"\t", _state)  # Emit tab separator for \tab and between \cell columns.
    elif _word == "u" and _val is not None:
      _state["in_header"] = False  # Transition out of RTF header phase on Unicode character escape.
      _code = _val + 65536 if _val < 0 else _val  # Convert signed 16-bit RTF \uN value to unsigned code point.
      if 0 <= _code <= sys.maxunicode and not (0xD800 <= _code <= 0xDFFF):
        _uni_char = _unichr(_code)  # Decode valid Unicode scalar value.
      else:
        _uni_char = u"\ufffd"  # Substitute Unicode replacement character for invalid code points.
      self._append_rtf_char(_uni_char, _state)  # Append decoded Unicode character to active paragraph.
      _state["skip_chars"] = _state.get("uc", 1)  # Skip following ANSI fallback characters per \ucN.
    elif _word == "uc" and _val is not None:
      _state["uc"] = max(0, _val)  # Update count of ANSI fallback characters skipped after \uN.
      if _state.get("in_header", False):
        _header_extra = _state.setdefault("header_extra", {})  # Preserve header-level \ucN declaration.
        _header_extra[_word] = _param
    elif _word == "pard":
      _state["in_header"] = False  # Exit header phase on paragraph property reset.
      _state["style_name"] = None  # Clear active named style on \pard reset.
      _state["align"] = "left"  # Reset justification to left.
      _state["left_indent"] = 0  # Reset left indentation to 0 twips.
      _state["first_indent"] = 0  # Reset first-line indentation to 0 twips.
      _state["right_indent"] = 0  # Reset right indentation to 0 twips.
      _state["space_before"] = 0  # Reset space-before to 0 twips.
      _state["space_after"] = 0  # Reset space-after to 0 twips.
      _state["line_spacing"] = 240  # Reset line spacing to single (240 twips).
      _state["page_break_before"] = False  # Reset page-break-before flag.
      _state["keep"] = False  # Reset keep-lines-together flag.
      _state["keep_next"] = False  # Reset keep-with-next flag.
      _state["tab_stops"] = []  # Clear custom tab stops.
      _state["next_tab_align"] = "left"  # Reset pending tab stop alignment to left.
      _state["para_extra"] = {}  # Clear preserved paragraph-level tags.
      _para = self._model.paragraphs[-1]  # Apply reset defaults to the active paragraph in the model.
      _para.style_name = None
      _para.align = "left"
      _para.left_indent = 0
      _para.first_indent = 0
      _para.right_indent = 0
      _para.space_before = 0
      _para.space_after = 0
      _para.line_spacing = 240
      _para.page_break_before = False
      _para.keep = False
      _para.keep_next = False
      _para.tab_stops = []
    elif _word == "ls" and _val is not None and _val > 0:
      _state["in_header"] = False  # Exit header phase on list override reference.
      if _ls_map is not None and _val in _ls_map:
        _para = self._model.paragraphs[-1]  # Target active paragraph for RTF 1.5+ list formatting.
        _ls_style, _ls_start, _ls_marker = _ls_map[_val]  # Unpack resolved list style, start, and marker style.
        _para.list_style = _ls_style
        _para.list_start = _ls_start
        if _ls_marker is not None:
          _para.list_marker_style = _ls_marker._clone(u"")  # Clone explicit list marker style template.
        _para.left_indent = max(-720, int(_state.get("left_indent", 720)) - 720)  # Adjust for 720-twip list column.
        _para.first_indent = int(_state.get("first_indent", -360)) + 360  # Adjust for 360-twip hanging marker.
    elif _word == "s" and _val is not None:
      _state["in_header"] = False  # Exit header phase on paragraph style reference.
      _resolved_style = _style_map.get(_val, None) if _style_map is not None else None  # Resolve style name.
      _state["style_name"] = _resolved_style  # Record active style name in parser state.
      _para = self._model.paragraphs[-1]  # Apply style properties to current paragraph.
      _para.style_name = _resolved_style
      if _resolved_style is not None:
        _matched_props = None  # Search model styles for matching style definition dictionary.
        _s_idx = 0
        while _s_idx < len(self._model.styles) and _matched_props is None:
          if self._model.styles[_s_idx][0] == _resolved_style:
            _matched_props = self._model.styles[_s_idx][1]
          _s_idx += 1
        if _matched_props is not None:
          _state["align"] = _matched_props.get("align", "left")
          _state["left_indent"] = int(_matched_props.get("left_indent", 0))
          _state["first_indent"] = int(_matched_props.get("first_indent", 0))
          _state["right_indent"] = int(_matched_props.get("right_indent", 0))
          _state["space_before"] = int(_matched_props.get("space_before", 0))
          _state["space_after"] = int(_matched_props.get("space_after", 0))
          _state["line_spacing"] = max(240, int(_matched_props.get("line_spacing", 240)))
          _state["keep_next"] = bool(_matched_props.get("keep_next", False))
          _state["page_break_before"] = bool(_matched_props.get("page_break_before", False))
          _state["tab_stops"] = list(_matched_props.get("tab_stops", []))
          _para.align = _state["align"]
          _para.left_indent = _state["left_indent"]
          _para.first_indent = _state["first_indent"]
          _para.right_indent = _state["right_indent"]
          _para.space_before = _state["space_before"]
          _para.space_after = _state["space_after"]
          _para.line_spacing = _state["line_spacing"]
          _para.keep_next = _state["keep_next"]
          _para.page_break_before = _state["page_break_before"]
          _para.list_style = _matched_props.get("list_style", "none")
          _para.tab_stops = list(_state["tab_stops"])
    elif _word == "plain":
      _state["font"] = self._model.default_font  # Reset font family to document default.
      _state["size"] = self._model.default_size  # Reset font size to document default.
      _state["bold"] = False  # Clear bold attribute.
      _state["italic"] = False  # Clear italic attribute.
      _state["underline"] = False  # Clear underline attribute.
      _state["strike"] = False  # Clear strikethrough attribute.
      _state["hidden"] = False  # Clear hidden text attribute.
      _state["rgba"] = None  # Reset foreground colour to automatic default.
      _state["script"] = "normal"  # Reset superscript/subscript state to normal baseline.
      _state["extra_tags"] = {}  # Clear preserved inline extra control words.
    elif _word == "paperw" and _val is not None and _val > 0:
      self._model.paper_width = _val  # Set document paper width in twips.
    elif _word == "paperh" and _val is not None and _val > 0:
      self._model.paper_height = _val  # Set document paper height in twips.
    elif _word == "lndscpsxn":
      if self._model.paper_width < self._model.paper_height:
        self._model.paper_width, self._model.paper_height = self._model.paper_height, self._model.paper_width
    elif _word == "margl" and _val is not None and _val >= 0:
      self._model.margin_left = _val  # Set left page margin in twips.
    elif _word == "margr" and _val is not None and _val >= 0:
      self._model.margin_right = _val  # Set right page margin in twips.
    elif _word == "margt" and _val is not None and _val >= 0:
      self._model.margin_top = _val  # Set top page margin in twips.
    elif _word == "margb" and _val is not None and _val >= 0:
      self._model.margin_bottom = _val  # Set bottom page margin in twips.
    elif _word in ("ql", "qc", "qr", "qj"):
      _state["in_header"] = False  # Exit header phase on paragraph justification tag.
      _state["align"] = {"ql": "left", "qc": "center", "qr": "right", "qj": "justify"}[_word]
      self._model.paragraphs[-1].align = _state["align"]  # Update active paragraph alignment.
    elif _word in ("tqc", "tqr", "tqdec"):
      _state["in_header"] = False  # Exit header phase on tab stop alignment modifier.
      _state["next_tab_align"] = {"tqc": "center", "tqr": "right", "tqdec": "decimal"}[_word]
    elif _word == "tx" and _val is not None:
      _state["in_header"] = False  # Exit header phase on custom tab stop definition.
      _tab_align = _state.get("next_tab_align", "left")  # Consume pending tab alignment modifier.
      _state["next_tab_align"] = "left"  # Reset pending tab alignment to left for subsequent stops.
      _stops = [(_p, _a) for (_p, _a) in _state.get("tab_stops", []) if _p != max(0, _val)]
      _stops.append((max(0, _val), _tab_align))  # Add custom tab stop at _val twips.
      _stops.sort(key=lambda _item: _item[0])  # Keep custom tab stops sorted ascending by position.
      _state["tab_stops"] = _stops
      self._model.paragraphs[-1].tab_stops = list(_stops)
    elif _word == "li" and _val is not None:
      _state["in_header"] = False  # Exit header phase on left indent tag.
      _state["left_indent"] = _val  # Store raw RTF left indent in twips.
      _para = self._model.paragraphs[-1]
      if _para.list_style != "none":
        _para.left_indent = max(-720, _val - 720)  # Subtract 720-twip default list indent offset.
      else:
        _para.left_indent = max(0, _val)  # Clamp non-list left indent to non-negative twips.
    elif _word == "fi" and _val is not None:
      _state["in_header"] = False  # Exit header phase on first-line indent tag.
      _state["first_indent"] = _val  # Store signed RTF first-line indent in twips.
      _para = self._model.paragraphs[-1]
      if _para.list_style != "none":
        _para.first_indent = _val + 360  # Add 360-twip hanging list marker offset.
      else:
        _para.first_indent = _val  # Store signed first-line indent directly.
    elif _word == "ri" and _val is not None:
      _state["in_header"] = False  # Exit header phase on right indent tag.
      _state["right_indent"] = max(0, _val)  # Store right indent in twips.
      self._model.paragraphs[-1].right_indent = max(0, _val)
    elif _word == "sb" and _val is not None:
      _state["in_header"] = False  # Exit header phase on space-before tag.
      _state["space_before"] = max(0, _val)  # Store space-before in twips.
      self._model.paragraphs[-1].space_before = max(0, _val)
    elif _word == "sa" and _val is not None:
      _state["in_header"] = False  # Exit header phase on space-after tag.
      _state["space_after"] = max(0, _val)  # Store space-after in twips.
      self._model.paragraphs[-1].space_after = max(0, _val)
    elif _word == "sl" and _val is not None:
      _state["in_header"] = False  # Exit header phase on line-spacing tag.
      _spacing_val = max(240, abs(_val))  # Clamp line spacing to at least single spacing (240 twips).
      _state["line_spacing"] = _spacing_val
      self._model.paragraphs[-1].line_spacing = _spacing_val
    elif _word == "slmult":
      _state["in_header"] = False  # Exit header phase on line-spacing multiplier flag.
    elif _word == "pagebb":
      _state["in_header"] = False  # Exit header phase on page-break-before flag.
      _enabled = (_val != 0)  # Enable unless explicitly turned off with \pagebb0.
      _state["page_break_before"] = _enabled
      self._model.paragraphs[-1].page_break_before = _enabled
    elif _word == "keep":
      _state["in_header"] = False  # Exit header phase on keep-lines-together flag.
      _enabled = (_val != 0)  # Enable unless explicitly turned off with \keep0.
      _state["keep"] = _enabled
      self._model.paragraphs[-1].keep = _enabled
    elif _word == "keepn":
      _state["in_header"] = False  # Exit header phase on keep-with-next flag.
      _enabled = (_val != 0)  # Enable unless explicitly turned off with \keepn0.
      _state["keep_next"] = _enabled
      self._model.paragraphs[-1].keep_next = _enabled
    elif _word == "b":
      _state["bold"] = (_val != 0)  # Toggle bold weight on \b or off on \b0.
    elif _word == "i":
      _state["italic"] = (_val != 0)  # Toggle italic slant on \i or off on \i0.
    elif _word == "ul":
      _state["underline"] = (_val != 0)  # Toggle underline decoration on \ul or off on \ul0.
    elif _word == "ulnone":
      _state["underline"] = False  # Explicitly disable underline decoration.
    elif _word == "strike":
      _state["strike"] = (_val != 0)  # Toggle strikethrough decoration on \strike or off on \strike0.
    elif _word == "v":
      _state["hidden"] = (_val != 0)  # Toggle hidden text flag on \v or off on \v0.
    elif _word == "super":
      _state["script"] = "normal" if _val == 0 else "super"  # Enable superscript or revert on \super0.
    elif _word == "sub":
      _state["script"] = "normal" if _val == 0 else "sub"  # Enable subscript or revert on \sub0.
    elif _word == "nosupersub":
      _state["script"] = "normal"  # Reset superscript/subscript mode to normal baseline.
    elif _word == "f" and _val is not None:
      _state["font"] = _font_map.get(_val, self._model.default_font)  # Resolve font family from \fonttbl.
    elif _word == "fs" and _val is not None:
      _state["size"] = max(1.0, _val / 2.0)  # Convert RTF half-points to point size.
    elif _word == "cf" and _val is not None:
      _state["rgba"] = _color_map.get(_val, None)  # Resolve foreground RGBA colour from \colortbl.
    elif _word in ("widowctrl", "nowidowctrl"):
      _para_extra = _state.setdefault("para_extra", {})  # Preserve widow/orphan control tags per paragraph.
      if _param == "0" and _word == "widowctrl":
        _para_extra.pop(_word, None)
      else:
        _para_extra[_word] = _param
    elif _word in ("deflang", "deflangfe", "viewkind", "viewscale"):
      if _state.get("in_header", False):
        _header_extra = _state.setdefault("header_extra", {})  # Preserve document header view/language settings.
        _header_extra[_word] = _param
    elif not _state.get("in_header", False) and _word not in (
      "rtf", "ansi", "ansicpg", "deff", "page", "ilvl",
      "sect", "sectd", "trowd", "intbl", "itap",
      "highlight", "cb", "chshdng", "chcbpat"
    ):
      _extra_tags = _state.setdefault("extra_tags", {})  # Preserve unrecognized inline RTF control words.
      if _param == "0":
        _extra_tags.pop(_word, None)
      else:
        _extra_tags[_word] = _param
    _result = None  # Assign single-exit return value.
    return _result

  def _apply_selected_char_attrs(self, **_attrs):
    # Apply character attributes to selected list markers, selected body runs, or pending typing style.
    _marker_paras, _has_text = self._get_selected_marker_paragraphs()
    _start_pos, _end_pos = self._get_model_selection()
    if _marker_paras or _start_pos != _end_pos:
      _bounds = self._buffer.get_selection_bounds()
      _saved_span = None
      if _marker_paras and len(_bounds) == 2:
        _b_start, _b_end = _bounds
        _saved_span = (
          (_b_start.get_line(), _b_start.get_line_offset()),
          (_b_end.get_line(), _b_end.get_line_offset())
        )
      _undo_pos = (_marker_paras[0], 0) if _marker_paras else _start_pos
      self._model._push_undo(_undo_pos)
      if _marker_paras:
        self._model._apply_marker_style(_marker_paras, **_attrs)
      if _start_pos != _end_pos:
        self._model._apply_run_style(*(_start_pos + _end_pos), **_attrs)
      if _saved_span is not None:
        self._sync_view_from_model()
        _res_start = self._buffer.get_iter_at_line_offset(_saved_span[0][0], _saved_span[0][1])
        _res_end = self._buffer.get_iter_at_line_offset(_saved_span[1][0], _saved_span[1][1])
        _it_start = _res_start[1] if isinstance(_res_start, tuple) else _res_start
        _it_end = _res_end[1] if isinstance(_res_end, tuple) else _res_end
        self._syncing_view = True
        try:
          self._buffer.select_range(_it_start, _it_end)
        finally:
          self._syncing_view = False
        self._sync_toolbar_to_cursor()
      else:
        self._sync_view_from_model(_start_pos, _end_pos)
    else:
      _style = self._active_style()
      for _key, _val in _attrs.items():
        setattr(_style, _key, _val)
      self._pending_style = _style
      self._pending_style_is_named = False
      self._sync_toolbar_to_cursor()
    _result = None
    return _result

  def _build_list_style_combo(self):
    # Build a Gtk.ComboBox storing list style codes in column 0 and display labels in column 1.
    _styles = [
      ("none", "None"), ("bullet", "Bullet"), ("dec", "1, 2, 3"),
      ("lcltr", "a, b, c"), ("ucltr", "A, B, C"), ("lcrm", "i, ii, iii"), ("ucrm", "I, II, III")
    ]
    _list_store = Gtk.ListStore(str, str)
    for _code, _label in _styles:
      _list_store.append([_code, _label])
    _combo = Gtk.ComboBox.new_with_model(_list_store)
    _combo.set_size_request(72, -1)
    #_combo.set_valign(Gtk.Align.CENTER)
    _text_renderer = Gtk.CellRendererText()
    _combo.pack_start(_text_renderer, True)
    _combo.add_attribute(_text_renderer, "text", 1)
    _combo.set_active(0)
    _result = _combo
    return _result

#   def _build_list_style_combo(self, _show_labels=False):
#     #  Build a Gtk.ComboBox populated with Cairo list thumbnails and optional text labels.
#     _styles = [
#       ("none", "None"), ("bullet", "Bullet"), ("dec", "1, 2, 3"),
#       ("lcltr", "a, b, c"), ("ucltr", "A, B, C"), ("lcrm", "i, ii, iii"), ("ucrm", "I, II, III")
#     ]
#     _list_store = Gtk.ListStore(str, GdkPixbuf.Pixbuf, str)
#     for _code, _label in _styles:
#       _list_store.append([_code, self._make_list_icon(_code), _label])
#     _combo = Gtk.ComboBox.new_with_model(_list_store)
#     _pixbuf_renderer = Gtk.CellRendererPixbuf()
#     _combo.pack_start(_pixbuf_renderer, False)
#     _combo.add_attribute(_pixbuf_renderer, "pixbuf", 1)
#     if _show_labels:
#       _text_renderer = Gtk.CellRendererText()
#       _combo.pack_start(_text_renderer, True)
#       _combo.add_attribute(_text_renderer, "text", 2)
#     _combo.set_active(0)
#     _result = _combo
#     return _result

  def _build_rtf_list_tables(self, _register_font, _register_color):
    #  Build RTF 1.5+ listtable and listoverridetable groups and map paragraph indices to \lsN IDs.
    _nfc_map = {
      "dec": 0,
      "ucrm": 1,
      "lcrm": 2,
      "ucltr": 3,
      "lcltr": 4,
      "bullet": 23
    }  # Map internal list_style codes to standard RTF \levelnfcN numbering types.
    _blocks = []  # Ordered list of (list_id, list_style, list_start, marker_style) definitions.
    _para_to_ls = {}  # Map paragraph index to 1-based \lsN list override identifier.
    _para_index = 0
    _para_count = len(self._model.paragraphs)
    while _para_index < _para_count:
      _para = self._model.paragraphs[_para_index]
      if _para.list_style != "none":
        _block_style = _para.list_style
        _block_start = max(1, int(_para.list_start))
        _marker_style = getattr(_para, "list_marker_style", None)
        _list_id = len(_blocks) + 1
        _blocks.append((_list_id, _block_style, _block_start, _marker_style))
        # Assign contiguous paragraphs sharing the same list style to this list override block.
        _scan_index = _para_index
        while _scan_index < _para_count and self._model.paragraphs[_scan_index].list_style == _block_style:
          _para_to_ls[_scan_index] = _list_id
          _scan_index += 1
        _para_index = _scan_index
      else:
        _para_index += 1

    if not _blocks:
      _result = ("", {})  # Omit list tables completely when the document contains no list paragraphs.
    else:
      _list_entries = []
      _override_entries = []
      for _list_id, _block_style, _block_start, _marker_style in _blocks:
        _nfc = _nfc_map.get(_block_style, 0)
        if _block_style == "bullet":
          _lvl_text = "\\leveltext\\'01\\u8226 ?;"  # Standard Unicode round bullet (U+2022) for cross-platform font support.
          _lvl_nums = "\\levelnumbers;"  # Bullets have no replaceable number placeholders.
          _font_idx = _register_font(_marker_style.font) if _marker_style is not None else 0
        else:
          _lvl_text = "\\leveltext\\'02\\'00.;"  # Number placeholder followed by period (e.g. "1.").
          _lvl_nums = "\\levelnumbers\\'01;"  # Mark byte offset 1 as the replaceable sequence counter.
          _font_idx = _register_font(_marker_style.font) if _marker_style is not None else 0
        _marker_tags = "\\f" + format(_font_idx, "d")
        if _marker_style is not None:
          _half_pts = int(round(_marker_style.size * 2.0))
          _marker_tags += "\\fs" + format(_half_pts, "d")
          if _marker_style.bold:
            _marker_tags += "\\b"
          if _marker_style.italic:
            _marker_tags += "\\i"
          _color_idx = _register_color(_marker_style.rgba)
          if _color_idx > 0:
            _marker_tags += "\\cf" + format(_color_idx, "d")
        _level_def = (
          "{\\listlevel\\levelnfc" + format(_nfc, "d")
          + "\\levelnfcn" + format(_nfc, "d")
          + "\\leveljc0\\leveljcn0\\levelfollow0"
          + "\\levelstartat" + format(_block_start, "d")
          + _lvl_text + _lvl_nums + _marker_tags
          + "\\fi-360\\li720}"
        )  # Format level 0 geometry and glyph template for LibreOffice, Word, and AbiWord.
        _list_entries.append(
          "{\\list\\listtemplateid" + format(_list_id, "d")
          + "\\listhybrid" + _level_def
          + "{\\listname ;}\\listid" + format(_list_id, "d") + "}"
        )
        _override_entries.append(
          "{\\listoverride\\listid" + format(_list_id, "d")
          + "\\listoverridecount0\\ls" + format(_list_id, "d") + "}"
        )
      _tables_str = (
        "{\\*\\listtable" + "".join(_list_entries) + "}"
        + "{\\*\\listoverridetable" + "".join(_override_entries) + "}"
      )
      _result = (_tables_str, _para_to_ls)
    return _result

  def _build_rtf_font_table(self, _fonts):
    # Serialize the RTF fonttbl group with Windows-compatible family and pitch tags.
    _font_entries = []  # Collect formatted RTF font definition blocks.
    _font_index = 0
    while _font_index < len(_fonts):
      _font_name = _fonts[_font_index]  # Fetch registered font family name at this index.
      _family_tags = self._rtf_font_family_tags(_font_name)  # Resolve RTF font family and pitch control words.
      _font_entries.append(
        "{\\f" + format(_font_index, "d") + _family_tags + "\\fcharset0 " + self._escape_rtf_text(_font_name) + ";}"
      )  # Format individual \fN font table entry with ANSI character set.
      _font_index += 1
    _result = "{\\fonttbl" + "".join(_font_entries) + "}"  # Wrap all entries in the RTF \fonttbl destination group.
    return _result

  def _build_rtf_stylesheet(self, _register_font, _register_color):
    #  Serialize self._model.styles in parent-first order into an RTF {\stylesheet ...} group.
    _id_by_name = {}
    for _entry_name, _entry_props in self._model.styles:
      _id_by_name[_entry_name] = int(_entry_props.get("style_id", 0))

    # Order styles topologically so \sbasedonN parent styles precede derived child styles.
    _ordered_styles = []
    _emitted_names = set()
    _remaining = list(self._model.styles)
    _progressed = True
    while _remaining and _progressed:
      _progressed = False
      _next_remaining = []
      for _entry_name, _entry_props in _remaining:
        _parent_name = _entry_props.get("based_on", None)
        if not _parent_name or _parent_name in _emitted_names or _parent_name not in _id_by_name:
          _ordered_styles.append((_entry_name, _entry_props))
          _emitted_names.add(_entry_name)
          _progressed = True
        else:
          _next_remaining.append((_entry_name, _entry_props))
      _remaining = _next_remaining
    for _entry_pair in _remaining:
      _ordered_styles.append(_entry_pair)

    _entries = []
    _align_tags = {"left": "\\ql", "center": "\\qc", "right": "\\qr", "justify": "\\qj"}
    _tab_align_tags = {"center": "\\tqc", "right": "\\tqr", "decimal": "\\tqdec"}
    for _style_name, _props in _ordered_styles:
      _style_id = int(_props.get("style_id", 0))
      _based_name = _props.get("based_on", None)
      _based_id = _id_by_name.get(_based_name, None) if _based_name else None
      _next_name = _props.get("next_style", DEFAULT_STYLE)
      _next_id = _id_by_name.get(_next_name, _id_by_name.get(DEFAULT_STYLE, 0))
      _header_part = "{\\s" + format(_style_id, "d")
      if _based_id is not None:
        _header_part += "\\sbasedon" + format(_based_id, "d")
      _header_part += "\\snext" + format(_next_id, "d")
      _parts = [_header_part, _align_tags.get(_props.get("align", "left"), "\\ql")]
      _style_list = _props.get("list_style", "none")
      _raw_left = int(_props.get("left_indent", 0))
      _raw_first = int(_props.get("first_indent", 0))
      if _style_list != "none":
        _numbering_style_tag = {
          "bullet": "\\pnlvlblt", "dec": "\\pnlvlbody\\pndec",
          "lcltr": "\\pnlvlbody\\pnlcltr", "ucltr": "\\pnlvlbody\\pnucltr",
          "lcrm": "\\pnlvlbody\\pnlcrm", "ucrm": "\\pnlvlbody\\pnucrm"
        }.get(_style_list, "\\pnlvlbody\\pndec")
        _parts.append("{\\*\\pn" + _numbering_style_tag + "}")
        _left_ind = max(0, _raw_left + 720)
        _first_ind = _raw_first - 360
      else:
        _left_ind = max(0, _raw_left)
        _first_ind = _raw_first
      _right_ind = int(_props.get("right_indent", 0))
      _space_b = int(_props.get("space_before", 0))
      _space_a = int(_props.get("space_after", 0))
      _line_sp = int(_props.get("line_spacing", 240))
      if _left_ind != 0:
        _parts.append("\\li" + format(_left_ind, "d"))
      if _first_ind != 0:
        _parts.append("\\fi" + format(_first_ind, "d"))
      if _right_ind != 0:
        _parts.append("\\ri" + format(_right_ind, "d"))
      if _space_b > 0:
        _parts.append("\\sb" + format(_space_b, "d"))
      if _space_a > 0:
        _parts.append("\\sa" + format(_space_a, "d"))
      if _line_sp > 240:
        _parts.append("\\sl" + format(_line_sp, "d") + "\\slmult1")
      if _props.get("page_break_before", False):
        _parts.append("\\pagebb")
      if _props.get("keep_next", False):
        _parts.append("\\keepn")
      for _stop_twips, _stop_align in _props.get("tab_stops", []):
        _parts.append(_tab_align_tags.get(_stop_align, "") + "\\tx" + format(int(_stop_twips), "d"))
      _font_idx = _register_font(_props.get("font", self._model.default_font))
      _color_idx = _register_color(_props.get("rgba", None))
      _half_pts = int(round(float(_props.get("size", self._model.default_size)) * 2.0))
      _parts.append("\\f" + format(_font_idx, "d") + "\\fs" + format(_half_pts, "d"))
      if _props.get("bold", False):
        _parts.append("\\b")
      if _props.get("italic", False):
        _parts.append("\\i")
      if _props.get("underline", False):
        _parts.append("\\ul")
      if _props.get("strike", False):
        _parts.append("\\strike")
      if _color_idx > 0:
        _parts.append("\\cf" + format(_color_idx, "d"))
      _parts.append(" " + self._escape_rtf_text(_style_name) + ";}")
      _entries.append("".join(_parts))
    _result = "{\\stylesheet" + "".join(_entries) + "}"
    return _result

  def _build_style_font_tab(self, _notebook):
    #  Build the Font page for Style and Font dialogs using the shared _choose_text_color dialog.
    _grid = Gtk.Grid()
    _grid.set_row_spacing(8)
    _grid.set_column_spacing(12)
    _grid.set_margin_top(8)
    _grid.set_margin_bottom(8)
    _grid.set_margin_start(12)
    _grid.set_margin_end(12)

    _font_combo = Gtk.ComboBoxText()
    _font_model = self._font_combo.get_model()
    for _row in _font_model:
      _font_combo.append_text(_row[0])
    _font_combo.set_hexpand(True)

    _size_spin = Gtk.SpinButton.new_with_range(6.0, 144.0, 1.0)
    _size_spin.set_digits(1)

    _style_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    _attr_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    _bold_check = Gtk.CheckButton.new_with_label("Bold")
    _italic_check = Gtk.CheckButton.new_with_label("Italic")
    _underline_check = Gtk.CheckButton.new_with_label("Underline")
    _strike_check = Gtk.CheckButton.new_with_label("Strikethrough")
    _attr_box.pack_start(_bold_check, False, False, 0)
    _attr_box.pack_start(_italic_check, False, False, 0)
    _attr_box.pack_start(_underline_check, False, False, 0)
    _attr_box.pack_start(_strike_check, False, False, 0)

    _effects_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    _super_check = Gtk.CheckButton.new_with_label("Superscript")
    _sub_check = Gtk.CheckButton.new_with_label("Subscript")
    _hidden_check = Gtk.CheckButton.new_with_label("Hidden")
    _effects_box.pack_start(_super_check, False, False, 0)
    _effects_box.pack_start(_sub_check, False, False, 0)
    _effects_box.pack_start(_hidden_check, False, False, 0)

    def _on_super_toggled(_btn):
      # Uncheck Subscript when Superscript is activated so script modes stay mutually exclusive.
      if _btn.get_active() and _sub_check.get_active():
        _sub_check.set_active(False)
      _done = None
      return _done

    def _on_sub_toggled(_btn):
      # Uncheck Superscript when Subscript is activated so script modes stay mutually exclusive.
      if _btn.get_active() and _super_check.get_active():
        _super_check.set_active(False)
      _done = None
      return _done

    _super_check.connect("toggled", _on_super_toggled)
    _sub_check.connect("toggled", _on_sub_toggled)
    _style_vbox.pack_start(_attr_box, False, False, 0)
    _style_vbox.pack_start(_effects_box, False, False, 0)

    _color_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _color_btn = Gtk.Button()
    _color_btn.set_size_request(44, 26)
    _swatch_area = Gtk.DrawingArea()
    _swatch_area.set_size_request(30, 14)
    _color_btn.add(_swatch_area)
    _color_btn._style_rgba = None
    _color_status = Gtk.Label(label="Automatic (default black)", xalign=0.0)

    def _draw_swatch(_area, _cr):
      # Paint the active colour swatch inside _color_btn (defaulting to black when Automatic).
      _alloc = _area.get_allocation()
      _rgba = _color_btn._style_rgba
      if _rgba is not None:
        _cr.set_source_rgba(_rgba[0], _rgba[1], _rgba[2], _rgba[3])
      else:
        _cr.set_source_rgba(0.0, 0.0, 0.0, 1.0)
      _cr.rectangle(0.0, 0.0, float(_alloc.width), float(_alloc.height))
      _cr.fill()
      _cr.set_source_rgb(0.35, 0.35, 0.35)
      _cr.set_line_width(1.0)
      _cr.rectangle(0.5, 0.5, max(0.0, float(_alloc.width) - 1.0), max(0.0, float(_alloc.height) - 1.0))
      _cr.stroke()
      _done = False
      return _done

    def _set_style_rgba(_new_rgba):
      # Store _new_rgba (or None for Automatic) on _color_btn and update status label and swatch.
      _color_btn._style_rgba = _new_rgba
      _color_status.set_text("Automatic" if _new_rgba is None else "")
      _swatch_area.queue_draw()
      _done = None
      return _done

    def _on_color_clicked(_btn):
      # Open the shared Colour chooser dialog parented to the active dialog.
      _top_win = _btn.get_toplevel()
      _parent_win = _top_win if isinstance(_top_win, Gtk.Window) else self
      _confirmed, _picked_rgba = self._choose_text_color(_parent_win, _color_btn._style_rgba)
      if _confirmed:
        _set_style_rgba(_picked_rgba)
      _done = None
      return _done

    _color_btn.set_style_rgba = _set_style_rgba
    _swatch_area.connect("draw", _draw_swatch)
    _color_btn.connect("clicked", _on_color_clicked)
    _color_row.pack_start(_color_btn, False, False, 0)
    _color_row.pack_start(_color_status, False, False, 0)

    _grid.attach(Gtk.Label(label="Font:", xalign=0.0), 0, 0, 1, 1)
    _grid.attach(_font_combo, 1, 0, 1, 1)
    _grid.attach(Gtk.Label(label="Size (pt):", xalign=0.0), 0, 1, 1, 1)
    _grid.attach(_size_spin, 1, 1, 1, 1)
    _grid.attach(Gtk.Label(label="Style:", xalign=0.0, yalign=0.0), 0, 2, 1, 1)
    _grid.attach(_style_vbox, 1, 2, 1, 1)
    _grid.attach(Gtk.Label(label="Colour:", xalign=0.0), 0, 3, 1, 1)
    _grid.attach(_color_row, 1, 3, 1, 1)

    if _notebook is not None:
      _notebook.append_page(_grid, Gtk.Label(label="Font"))
    _result = {
      "container": _grid,
      "font_combo": _font_combo,
      "size_spin": _size_spin,
      "bold_check": _bold_check,
      "italic_check": _italic_check,
      "underline_check": _underline_check,
      "strike_check": _strike_check,
      "super_check": _super_check,
      "sub_check": _sub_check,
      "hidden_check": _hidden_check,
      "color_btn": _color_btn
    }
    return _result

  def _build_style_list_tabs_tab(self, _notebook):
    #  Build the List & Tabs page of the Modify Style dialog modeled on Format -> Tabs.
    _vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    _vbox.set_margin_top(12)
    _vbox.set_margin_bottom(12)
    _vbox.set_margin_start(12)
    _vbox.set_margin_end(12)

    _list_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)  # List style dropdown row.
    _list_row.pack_start(Gtk.Label(label="List style:", xalign=0.0), False, False, 0)
    _list_combo = self._build_list_style_combo()
    _list_combo.set_size_request(130, -1)
    _list_row.pack_start(_list_combo, False, False, 0)
    _vbox.pack_start(_list_row, False, False, 0)

    _columns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)  # Left list + right Position/Buttons.
    _vbox.pack_start(_columns, True, True, 0)

    _scrolled = Gtk.ScrolledWindow()
    _scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
    _scrolled.set_shadow_type(Gtk.ShadowType.IN)
    _scrolled.set_size_request(180, 85)  # Match Paragraph tab height so Gtk.Notebook adds no extra bottom gap.
    _tab_listbox = Gtk.ListBox()

    _tab_listbox.set_selection_mode(Gtk.SelectionMode.SINGLE)
    _scrolled.add(_tab_listbox)
    _columns.pack_start(_scrolled, False, False, 0)

    _right_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    _pos_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _pos_row.pack_start(Gtk.Label(label="Tab position (in):", xalign=0.0), False, False, 0)
    _max_in = round(max(1.0, float(self._model.paper_width - self._model.margin_left - self._model.margin_right) / 1440.0), 4)
    _pos_spin = Gtk.SpinButton(adjustment=Gtk.Adjustment(0.5, 0.0, _max_in, 0.125, 0.5), climb_rate=0.125, digits=4)
    _pos_row.pack_start(_pos_spin, True, True, 0)
    _right_box.pack_start(_pos_row, False, False, 0)

    _btn_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _add_btn = Gtk.Button(label="Add")
    _del_btn = Gtk.Button(label="Delete")
    _btn_row.pack_start(_add_btn, False, False, 0)
    _btn_row.pack_start(_del_btn, False, False, 0)
    _right_box.pack_start(_btn_row, False, False, 0)
    _columns.pack_start(_right_box, True, True, 0)

    _working_stops = []  # Mutable list of (twips, align) pairs synced with _tab_listbox.

    def _tab_sort_key(_stop_pair):
      # Return twips offset for sorting tab stops ascending.
      _pos_val = _stop_pair[0]
      return _pos_val

    def _rebuild_rows():
      # Rebuild ListBox rows from _working_stops.
      _working_stops.sort(key=_tab_sort_key)
      for _child in _tab_listbox.get_children():
        _tab_listbox.remove(_child)
      for _stop_twips, _stop_align in _working_stops:
        _row = Gtk.ListBoxRow()
        _row._stop_data = (_stop_twips, _stop_align)
        _lbl = Gtk.Label(label=format(float(_stop_twips) / 1440.0, ".4f") + " in", xalign=0.0)
        _lbl.set_margin_start(6)
        _lbl.set_margin_top(2)
        _lbl.set_margin_bottom(2)
        _row.add(_lbl)
        _tab_listbox.add(_row)
      _tab_listbox.show_all()
      _done = None
      return _done

    def _on_add(_btn):
      # Insert or replace a Left tab stop in _working_stops from _pos_spin.
      _new_twips = max(0, int(round(_pos_spin.get_value() * 1440.0)))
      _filtered = [(_p, _a) for (_p, _a) in _working_stops if _p != _new_twips]
      del _working_stops[:]
      _working_stops.extend(_filtered)
      _working_stops.append((_new_twips, "left"))
      _rebuild_rows()
      _done = None
      return _done

    def _on_delete(_btn):
      # Remove the selected tab stop row from _working_stops.
      _sel = _tab_listbox.get_selected_row()
      if _sel is not None and getattr(_sel, "_stop_data", None) is not None:
        _rem_twips = _sel._stop_data[0]
        _filtered = [(_p, _a) for (_p, _a) in _working_stops if _p != _rem_twips]
        del _working_stops[:]
        _working_stops.extend(_filtered)
        _rebuild_rows()
      _done = None
      return _done

    _add_btn.connect("clicked", _on_add)
    _del_btn.connect("clicked", _on_delete)
    _notebook.append_page(_vbox, Gtk.Label(label="List & Tabs"))
    _result = {
      "list_combo": _list_combo,
      "working_stops": _working_stops,
      "rebuild_rows": _rebuild_rows
    }
    return _result

  def _build_style_para_tab(self, _notebook):
    #  Build the Paragraph page of the Modify Style dialog and return its widget dictionary.
    _grid = Gtk.Grid()  # Match the two-column layout of Format -> Paragraph.
    _grid.set_row_spacing(8)
    _grid.set_column_spacing(10)
    _grid.set_margin_top(12)
    _grid.set_margin_bottom(12)
    _grid.set_margin_start(12)
    _grid.set_margin_end(12)

    _indent_hdr = Gtk.Label(xalign=0.0)
    _indent_hdr.set_markup("<b>Indentation (inches)</b>")
    _spacing_hdr = Gtk.Label(xalign=0.0)
    _spacing_hdr.set_markup("<b>Spacing (points)</b>")
    _grid.attach(_indent_hdr, 0, 0, 2, 1)
    _grid.attach(_spacing_hdr, 3, 0, 2, 1)

    _spacer = Gtk.Box()
    _spacer.set_hexpand(True)
    _grid.attach(_spacer, 2, 0, 1, 7)

    _left_adj = Gtk.Adjustment(value=0.0, lower=-0.5, upper=5.0, step_increment=0.05, page_increment=0.25)
    _right_adj = Gtk.Adjustment(value=0.0, lower=0.0, upper=5.0, step_increment=0.05, page_increment=0.25)
    _first_adj = Gtk.Adjustment(value=0.0, lower=-5.0, upper=5.0, step_increment=0.05, page_increment=0.25)
    _left_spin = Gtk.SpinButton(adjustment=_left_adj, climb_rate=0.05, digits=2)
    _right_spin = Gtk.SpinButton(adjustment=_right_adj, climb_rate=0.05, digits=2)
    _first_spin = Gtk.SpinButton(adjustment=_first_adj, climb_rate=0.05, digits=2)
    _align_combo = Gtk.ComboBoxText()
    for _code, _text in [("left", "Left"), ("center", "Centre"), ("right", "Right"), ("justify", "Justified")]:
      _align_combo.append(_code, _text)

    _before_adj = Gtk.Adjustment(value=0, lower=0, upper=144, step_increment=1, page_increment=6)
    _after_adj = Gtk.Adjustment(value=0, lower=0, upper=144, step_increment=1, page_increment=6)
    _before_spin = Gtk.SpinButton(adjustment=_before_adj, climb_rate=1.0, digits=0)
    _after_spin = Gtk.SpinButton(adjustment=_after_adj, climb_rate=1.0, digits=0)
    _line_combo = Gtk.ComboBoxText()
    for _code, _label in [("240", "1.0"), ("276", "1.15"), ("360", "1.5"), ("480", "2.0")]:
      _line_combo.append(_code, _label)
    _keep_next_check = Gtk.CheckButton.new_with_label("Keep with next")
    _page_break_check = Gtk.CheckButton.new_with_label("Page break before")  # Start paragraph on a new page.
    _pin_style_check = Gtk.CheckButton.new_with_label("Pin style")  # Keep same style on Enter when checked.

    _grid.attach(Gtk.Label(label="Left:", xalign=0.0), 0, 1, 1, 1)
    _grid.attach(_left_spin, 1, 1, 1, 1)
    _grid.attach(Gtk.Label(label="Right:", xalign=0.0), 0, 2, 1, 1)
    _grid.attach(_right_spin, 1, 2, 1, 1)
    _grid.attach(Gtk.Label(label="First line:", xalign=0.0), 0, 3, 1, 1)
    _grid.attach(_first_spin, 1, 3, 1, 1)
    _grid.attach(Gtk.Label(label="Alignment:", xalign=0.0), 0, 4, 1, 1)
    _grid.attach(_align_combo, 1, 4, 1, 1)

    _grid.attach(Gtk.Label(label="Before:", xalign=0.0), 3, 1, 1, 1)
    _grid.attach(_before_spin, 4, 1, 1, 1)
    _grid.attach(Gtk.Label(label="After:", xalign=0.0), 3, 2, 1, 1)
    _grid.attach(_after_spin, 4, 2, 1, 1)
    _grid.attach(Gtk.Label(label="Line spacing:", xalign=0.0), 3, 3, 1, 1)
    _grid.attach(_line_combo, 4, 3, 1, 1)
    _grid.attach(_keep_next_check, 3, 4, 2, 1)
    _grid.attach(_page_break_check, 3, 5, 2, 1)  # Place Page break before directly below Keep with next.
    _grid.attach(_pin_style_check, 3, 6, 2, 1)  # Place Pin style below Page break before.

    _notebook.append_page(_grid, Gtk.Label(label="Paragraph"))
    _result = {
      "left_spin": _left_spin,
      "right_spin": _right_spin,
      "first_spin": _first_spin,
      "align_combo": _align_combo,
      "before_spin": _before_spin,
      "after_spin": _after_spin,
      "line_combo": _line_combo,
      "keep_next_check": _keep_next_check,
      "page_break_check": _page_break_check,
      "pin_style_check": _pin_style_check
    }
    return _result

  def _build_tabs(self, _paragraph, _is_list, _dpi=96.0, _marker_width_units=0):
    #  Build a Pango.TabArray for Gtk.TextView aligned to ruler coordinates for indented and list paragraphs.
    _result = None  # Initialize single-exit return value.
    _units_per_twip = float(_dpi) / 1440.0  # Convert twips (1440 per inch) into target DPI units.
    _default_tab = int(round(720.0 * _units_per_twip))  # Compute standard 0.5-inch ruler grid step in target units.
    _half_tab = int(round(360.0 * _units_per_twip))  # Compute 0.25-inch list marker inset in target units.
    _user_left_units = int(round(float(getattr(_paragraph, "left_indent", 0)) * _units_per_twip))  # Convert paragraph left indent to target units.
    _user_first_units = int(round(float(getattr(_paragraph, "first_indent", 0)) * _units_per_twip))  # Convert first-line indent to target units.
    _align_map = {
      "left": Pango.TabAlign.LEFT,  # Map left-aligned RTF tab stops to Pango left alignment.
      "center": getattr(Pango.TabAlign, "CENTER", Pango.TabAlign.LEFT),  # Map centered tab stops with left fallback.
      "right": getattr(Pango.TabAlign, "RIGHT", Pango.TabAlign.LEFT),  # Map right-aligned tab stops with left fallback.
      "decimal": getattr(Pango.TabAlign, "DECIMAL", Pango.TabAlign.LEFT)  # Map decimal-aligned tab stops with left fallback.
    }

    # Gtk.TextView anchors subsequent TabArray stops after left_margin while measuring stop 0 from line 1's marker start.
    _tab_origin = (_default_tab + _user_left_units) if _is_list else _user_left_units  # Compute Gtk.TextView left_margin relative to printable left margin.

    _stops = []  # Accumulate ordered (Pango.TabAlign, relative_offset) pairs.
    _minimum_relative_position = 0  # Track minimum left_margin-relative offset for user-defined tab stops.
    if _is_list:
      # Compute marker start and advance line 1 to the next 0.5-inch grid stop only when the marker overflows the body column.
      _marker_start = _half_tab + _user_left_units + _user_first_units  # Compute list marker X start from printable left margin.
      _desired_line_start = _tab_origin + max(0, _user_first_units)  # Compute target line-1 text start from printable left margin.
      _marker_right_edge = _marker_start + int(_marker_width_units)  # Compute right edge of rendered bullet or numeral.
      if _marker_right_edge > _desired_line_start:
        # Snap line 1 forward to the next 0.5-inch ruler grid stop when a wide marker overflows the body column.
        _desired_line_start = ((_marker_right_edge // _default_tab) + 1) * _default_tab  # Find next 0.5-inch grid multiple past marker.
      _marker_tab = max(1, _desired_line_start - _marker_start)  # Measure stop 0 from marker start so line 1 lands at _desired_line_start.
      _stops.append((Pango.TabAlign.LEFT, _marker_tab))  # Insert stop 0 to advance from list marker to line 1 body start.
      _minimum_relative_position = max(0, _desired_line_start - _tab_origin)  # Require user stops to fall past _desired_line_start.

    # Convert paragraph custom tab stops from ruler coordinates into left_margin-relative offsets.
    _custom_stops = getattr(_paragraph, "tab_stops", [])  # Retrieve ordered (position_twips, alignment) custom stops from the paragraph.
    _last_position = _minimum_relative_position if _is_list else 0  # Track furthest relative stop placed so default padding follows it.
    for _position_twips, _tab_alignment in _custom_stops:
      _ruler_units = int(round(float(_position_twips) * _units_per_twip))  # Convert custom stop position from twips to target DPI units.
      _relative_units = _ruler_units - _tab_origin  # Express custom stop offset relative to Gtk.TextView left_margin.
      if _relative_units > _minimum_relative_position:
        _stops.append((_align_map.get(_tab_alignment, Pango.TabAlign.LEFT), _relative_units))  # Append custom stop at its exact ruler position.
        _last_position = max(_last_position, _relative_units)  # Advance furthest stop tracker past this custom stop.

    # Pad with 16 default 0.5-inch grid stops aligned to ruler inch and half-inch marks.
    _absolute_cursor = _tab_origin + _last_position  # Compute furthest stop position relative to printable left margin.
    _next_absolute_grid = ((_absolute_cursor // _default_tab) + 1) * _default_tab  # Find the next 0.5-inch ruler grid multiple past _absolute_cursor.
    _pad_count = 0  # Count how many default 0.5-inch grid stops have been appended.
    while _pad_count < 16:
      _relative_grid = _next_absolute_grid - _tab_origin  # Express grid stop offset relative to Gtk.TextView left_margin.
      if _relative_grid > _minimum_relative_position:
        _stops.append((Pango.TabAlign.LEFT, _relative_grid))  # Append left-aligned default 0.5-inch grid stop.
        _pad_count += 1  # Increment count of added default grid stops.
      _next_absolute_grid += _default_tab  # Advance to the next 0.5-inch ruler grid multiple.

    # Populate and return the final Pango.TabArray in target DPI units.
    _tab_array = Pango.TabArray.new(len(_stops), True)  # Allocate a Pango.TabArray measured in pixels rather than Pango units.
    for _index, (_pango_align, _position_units) in enumerate(_stops):
      _tab_array.set_tab(_index, _pango_align, _position_units)  # Write each tab stop's alignment and relative offset into the array.
    _result = _tab_array  # Assign completed tab array to single-exit return variable.
    return _result

  def _choose_text_color(self, _parent_window, _initial_rgba):
    # Show a shared Colour chooser dialog with an Automatic (default black) checkbox and return (confirmed, rgba).
    _dialog = Gtk.ColorChooserDialog(title="Colour", transient_for=_parent_window, modal=True)  # Modal colour chooser.
    _is_auto = (_initial_rgba is None)  # True when automatic default black colour is active.
    _syncing_auto = [True]  # Guard against recursive signal notifications during setup.
    _start_gdk = Gdk.RGBA()
    if _initial_rgba is not None:
      _start_gdk.red, _start_gdk.green, _start_gdk.blue, _start_gdk.alpha = _initial_rgba
    else:
      _start_gdk.red, _start_gdk.green, _start_gdk.blue, _start_gdk.alpha = (0.0, 0.0, 0.0, 1.0)
    _dialog.set_rgba(_start_gdk)  # Pre-select current colour swatch in chooser.

    _content = _dialog.get_content_area()  # Fetch dialog content area to pack Automatic toggle below chooser.
    _auto_check = Gtk.CheckButton.new_with_label("Automatic (default black)")  # Shared Automatic toggle.
    _auto_check.set_margin_start(12)
    _auto_check.set_margin_end(12)
    _auto_check.set_margin_top(4)
    _auto_check.set_margin_bottom(6)
    _auto_check.set_active(_is_auto)  # Reflect initial automatic state.

    def _on_auto_toggled(_btn):
      # Reset chooser swatch to black when Automatic is checked while keeping Select/OK enabled.
      if not _syncing_auto[0] and _btn.get_active():
        _syncing_auto[0] = True
        _black = Gdk.RGBA()
        _black.red, _black.green, _black.blue, _black.alpha = (0.0, 0.0, 0.0, 1.0)
        _dialog.set_rgba(_black)  # Preview default black swatch when Automatic is checked.
        _syncing_auto[0] = False
      _done = None
      return _done

    def _on_rgba_notified(_dlg, _pspec):
      # Uncheck Automatic (default black) automatically when the user selects a custom colour swatch.
      if not _syncing_auto[0] and _auto_check.get_active():
        _syncing_auto[0] = True
        _auto_check.set_active(False)  # Switch to custom colour mode when user picks a swatch.
        _syncing_auto[0] = False
      _done = None
      return _done

    _auto_check.connect("toggled", _on_auto_toggled)
    _dialog.connect("notify::rgba", _on_rgba_notified)
    _content.pack_end(_auto_check, False, False, 0)  # Place Automatic checkbox below the colour grid.
    _auto_check.show()
    _syncing_auto[0] = False  # Enable interactive notifications once dialog widgets are initialized.

    if _dialog.run() == Gtk.ResponseType.OK:
      if _auto_check.get_active():
        _result = (True, None)  # Return None when Automatic (default black) is selected.
      else:
        _col = _dialog.get_rgba()  # Read custom RGBA colour chosen by user.
        _rgba = (round(_col.red, 4), round(_col.green, 4), round(_col.blue, 4), round(_col.alpha, 4))
        _result = (True, _rgba)  # Return normalized 4-channel RGBA tuple.
    else:
      _result = (False, _initial_rgba)  # Return unchanged colour on Cancel.
    _dialog.destroy()
    return _result

  def _clear_character_formatting(self):
    #  Reset selected text, selected list markers, or pending typing style to each paragraph's base style.
    _result = None  # Initialize single-exit return value.
    _style_map = dict(self._model.styles)  # Map style_name -> style property dictionary from document model.
    _default_props = _style_map.get(DEFAULT_STYLE, {})  # Fallback Normal style properties for unstyled paragraphs.

    def _base_attrs_for(_para):
      #  Return the base character attribute dictionary defined by _para's active paragraph style.
      _style_name = getattr(_para, "style_name", None) or DEFAULT_STYLE  # Resolve active style or Normal fallback.
      _props = _style_map.get(_style_name, _default_props)  # Look up style property dictionary.
      _attrs = {
        "font": _props.get("font", self._model.default_font),
        "size": float(_props.get("size", self._model.default_size)),
        "bold": bool(_props.get("bold", False)),
        "italic": bool(_props.get("italic", False)),
        "underline": bool(_props.get("underline", False)),
        "strike": bool(_props.get("strike", False)),
        "script": "normal",
        "hidden": False,
        "rgba": _props.get("rgba", None)
      }  # Assemble baseline character attributes without altering paragraph alignment or indentation.
      return _attrs

    # Inspect active selection for highlighted list markers or body text spans.
    _marker_paras, _ = self._get_selected_marker_paragraphs()  # Detect selected bullet or number markers.
    _start_pos, _end_pos = self._get_model_selection()  # Fetch ordered selection start and end coordinates.
    if _marker_paras or _start_pos != _end_pos:
      _undo_pos = (_marker_paras[0], 0) if _marker_paras else _start_pos  # Choose anchor for undo snapshot.
      self._model._push_undo(_undo_pos)  # Snapshot document before resetting character formatting.
      for _marker_para_index in _marker_paras:
        self._model.paragraphs[_marker_para_index].list_marker_style = None  # Revert marker to inherit run style.
      if _start_pos != _end_pos:
        # Reset selected text slice in each spanned paragraph back to that paragraph's own base style.
        for _para_index in range(_start_pos[0], _end_pos[0] + 1):
          _para = self._model.paragraphs[_para_index]  # Target paragraph in active selection.
          _slice_from = _start_pos[1] if _para_index == _start_pos[0] else 0  # Clamp slice start to paragraph.
          _slice_to = _end_pos[1] if _para_index == _end_pos[0] else _para._length()  # Clamp slice end.
          if _slice_from < _slice_to:
            _saved_style_name = _para.style_name  # Preserve named style across font/size reset.
            self._model._apply_run_style(_para_index, _slice_from, _para_index, _slice_to, **_base_attrs_for(_para))
            _para.style_name = _saved_style_name  # Restore named style association after resetting runs.
      self._pending_style = None  # Clear any transient typing style override.
      self._pending_style_is_named = False
      self._sync_view_from_model(_start_pos, _end_pos)  # Re-render buffer and preserve active selection.
    else:
      # At a collapsed caret, reset pending typing style so subsequent keystrokes use the paragraph's base style.
      _para_index = max(0, min(_start_pos[0], len(self._model.paragraphs) - 1))  # Clamp paragraph index.
      _para = self._model.paragraphs[_para_index]  # Inspect active paragraph at caret.
      _attrs = _base_attrs_for(_para)  # Resolve base character formatting from active paragraph style.
      self._pending_style = _text_run(
        u"", _attrs["font"], _attrs["size"], _attrs["bold"], _attrs["italic"],
        _attrs["underline"], _attrs["rgba"], "normal", "", _attrs["strike"], False
      )  # Store clean base run template for upcoming typing.
      self._pending_style_is_named = False
      self._sync_toolbar_to_cursor()  # Update toolbar toggles and font controls to reflect reset style.
    return _result

#   def _commit_modified_style(self, _chosen_idx, _font_widgets, _para_widgets, _tabs_widgets, _start_pos, _end_pos):
#     #  Save edited dialog settings into self._model.styles and re-apply to matching paragraphs.
#     _style_name, _old_props = self._model.styles[_chosen_idx]
#     self._model._push_undo(_start_pos)  # Snapshot document before updating style across paragraphs.

#     _chosen_font = _font_widgets["font_combo"].get_active_text() or _old_props.get("font", self._model.default_font)
#     _chosen_size = round(float(_font_widgets["size_spin"].get_value()), 1)
#     if _font_widgets["auto_color_check"].get_active():
#       _chosen_rgba = None
#     else:
#       _col = _font_widgets["color_btn"].get_rgba()
#       _chosen_rgba = (round(_col.red, 4), round(_col.green, 4), round(_col.blue, 4), round(_col.alpha, 4))

#     _list_iter = _tabs_widgets["list_combo"].get_active_iter()
#     _list_code = (
#       _tabs_widgets["list_combo"].get_model().get_value(_list_iter, 0)
#       if _list_iter is not None
#       else "none"
#     )

#     _updated_props = dict(_old_props)  # Preserve hidden metadata such as style_id and next_style.
#     _updated_props["font"] = _chosen_font
#     _updated_props["size"] = _chosen_size
#     _updated_props["bold"] = bool(_font_widgets["bold_check"].get_active())
#     _updated_props["italic"] = bool(_font_widgets["italic_check"].get_active())
#     _updated_props["underline"] = bool(_font_widgets["underline_check"].get_active())
#     _updated_props["rgba"] = _chosen_rgba
#     _updated_props["left_indent"] = max(0, int(round(_para_widgets["left_spin"].get_value() * 1440.0)))
#     _updated_props["right_indent"] = max(0, int(round(_para_widgets["right_spin"].get_value() * 1440.0)))
#     _updated_props["first_indent"] = int(round(_para_widgets["first_spin"].get_value() * 1440.0))
#     _updated_props["align"] = _para_widgets["align_combo"].get_active_id() or "left"
#     _updated_props["space_before"] = max(0, int(round(_para_widgets["before_spin"].get_value() * 20.0)))
#     _updated_props["space_after"] = max(0, int(round(_para_widgets["after_spin"].get_value() * 20.0)))
#     _updated_props["line_spacing"] = max(240, int(_para_widgets["line_combo"].get_active_id() or "240"))
#     _updated_props["keep_next"] = bool(_para_widgets["keep_next_check"].get_active())
#     _updated_props["list_style"] = _list_code
#     _updated_props["tab_stops"] = list(_tabs_widgets["working_stops"])
#     self._model.styles[_chosen_idx] = (_style_name, _updated_props)

#     if _style_name == DEFAULT_STYLE:
#       self._model.default_font = _chosen_font  # Keep document default font aligned with Normal.
#       self._model.default_size = _chosen_size  # Keep document default point size aligned with Normal.

#     # Re-apply updated style across all paragraphs using _style_name (and active selection if unstyled).
#     _p_idx = 0
#     while _p_idx < len(self._model.paragraphs):
#       _para = self._model.paragraphs[_p_idx]
#       _in_selection = (_start_pos[0] <= _p_idx <= _end_pos[0])
#       if _para.style_name == _style_name or (_in_selection and _para.style_name is None):
#         self._model._apply_named_style(_p_idx, _p_idx, _style_name)
#       _p_idx += 1

#     self._pending_style = None
#     self._pending_style_is_named = False
#     _bound_pos = _end_pos if _start_pos != _end_pos else None
#     self._sync_view_from_model(_start_pos, _bound_pos)
#     self._textview.grab_focus()
#     _result = None
#     return _result

  def _commit_style_dialog(self, _working_styles, _deleted_names, _sel_idx, _new_name, _orig_para_style, _font_widgets, _para_widgets, _tabs_widgets, _start_pos, _end_pos):
    # Commit modified, newly created, or deleted styles, cascade based_on inheritance, and preserve inline overrides.
    self._model._push_undo(_start_pos)  # Snapshot document before applying style updates.
    _chosen_font = _font_widgets["font_combo"].get_active_text() or self._model.default_font  # Read chosen font.
    _chosen_size = round(float(_font_widgets["size_spin"].get_value()), 1)  # Read chosen point size.
    _chosen_rgba = _font_widgets["color_btn"]._style_rgba  # Read Automatic (None) or custom RGBA tuple from swatch.

    _list_iter = _tabs_widgets["list_combo"].get_active_iter()  # Read active list style iterator.
    _list_code = (
      _tabs_widgets["list_combo"].get_model().get_value(_list_iter, 0)
      if _list_iter is not None
      else "none"
    )  # Read selected list style code from List & Tabs page.

    _pin_check = _para_widgets["pin_style_check"]  # Read Pin style checkbox widget.
    _is_pinned = bool(_pin_check.get_active())  # Check whether Pin style is enabled.
    _pin_changed = bool(getattr(_pin_check, "_pin_toggled", False))  # Check if user toggled Pin style.

    _old_style_snapshots = {}  # Map style_name -> copy of prior properties for diffing and inheritance.
    for _s_name, _s_props in self._model.styles:
      _old_style_snapshots[_s_name] = dict(_s_props, tab_stops=list(_s_props.get("tab_stops", [])))

    _is_new = (_sel_idx == len(_working_styles))  # True when creating a new style from "New Style...".
    _target_name = None  # Name of style being created or modified, or None if only deleting styles.
    if _is_new:
      _max_id = -1  # Track highest existing RTF \sN style ID.
      for _entry_name, _entry_props in _working_styles:
        _entry_id = int(_entry_props.get("style_id", 0))
        if _entry_id > _max_id:
          _max_id = _entry_id  # Assign next free RTF \sN identifier.
      _parent_style = _orig_para_style if (_orig_para_style and _orig_para_style not in _deleted_names) else DEFAULT_STYLE
      _target_name = _new_name  # Use trimmed style name entered in Create mode.
      _base_props = {
        "style_id": _max_id + 1,
        "next_style": _target_name if _is_pinned else DEFAULT_STYLE,
        "based_on": _parent_style
      }  # Base new style on the active style and set next_style from Pin style.
    elif 0 <= _sel_idx < len(_working_styles):
      _target_name, _old_props = _working_styles[_sel_idx]  # Unpack selected style name and prior dictionary.
      _base_props = dict(_old_props)  # Preserve existing style_id, next_style, and based_on metadata.
      if _is_pinned:
        _base_props["next_style"] = _target_name  # Pin style so pressing Enter keeps this style.
      elif _pin_changed or _base_props.get("next_style") == _target_name:
        _base_props["next_style"] = DEFAULT_STYLE  # Revert to Normal on Enter when unpinned.
    else:
      _base_props = None  # No target style selected (e.g., after deleting a style without selecting another).

    if _base_props is not None and _target_name is not None:
      _base_props["font"] = _chosen_font  # Save font family name.
      _base_props["size"] = _chosen_size  # Save font size in points.
      _base_props["bold"] = bool(_font_widgets["bold_check"].get_active())  # Save bold flag.
      _base_props["italic"] = bool(_font_widgets["italic_check"].get_active())  # Save italic flag.
      _base_props["underline"] = bool(_font_widgets["underline_check"].get_active())  # Save underline flag.
      _base_props["strike"] = bool(_font_widgets["strike_check"].get_active())  # Save strikethrough flag.
      _base_props["rgba"] = _chosen_rgba  # Save foreground RGBA tuple or None.
      _min_left_twips = -720 if _list_code != "none" else 0  # Allow hanging list offsets down to -0.50 in.
      _base_props["left_indent"] = max(_min_left_twips, int(round(_para_widgets["left_spin"].get_value() * 1440.0)))
      _base_props["right_indent"] = max(0, int(round(_para_widgets["right_spin"].get_value() * 1440.0)))
      _base_props["first_indent"] = int(round(_para_widgets["first_spin"].get_value() * 1440.0))
      _base_props["align"] = _para_widgets["align_combo"].get_active_id() or "left"
      _base_props["space_before"] = max(0, int(round(_para_widgets["before_spin"].get_value() * 20.0)))
      _base_props["space_after"] = max(0, int(round(_para_widgets["after_spin"].get_value() * 20.0)))
      _base_props["line_spacing"] = max(240, int(_para_widgets["line_combo"].get_active_id() or "240"))
      _base_props["keep_next"] = bool(_para_widgets["keep_next_check"].get_active())
      _base_props["page_break_before"] = bool(_para_widgets["page_break_check"].get_active())
      _base_props["list_style"] = _list_code  # Save list style code.
      _base_props["tab_stops"] = list(_tabs_widgets["working_stops"])  # Copy custom tab stop list.
      if _is_new:
        _working_styles.append((_target_name, _base_props))  # Append newly created style to working list.
      else:
        _working_styles[_sel_idx] = (_target_name, _base_props)  # Update modified style in place.
    _inheritable_keys = (
      "font", "size", "bold", "italic", "underline", "strike", "rgba",
      "align", "left_indent", "right_indent", "first_indent",
      "space_before", "space_after", "line_spacing",
      "keep_next", "page_break_before", "list_style", "tab_stops"
    )  # Style keys eligible to cascade from a parent style to derived child styles.
    _updated_styles = set()  # Track modified style plus any child styles updated via based_on inheritance.

    def _cascade_to_children(_parent_name, _old_parent, _new_parent, _visited):
      # Propagate changed properties from _parent_name to any child style whose value matched _old_parent.
      _c_idx = 0  # Scan _working_styles for styles derived from _parent_name.
      while _c_idx < len(_working_styles):
        _c_name, _c_props = _working_styles[_c_idx]
        if _c_props.get("based_on") == _parent_name and _c_name not in _visited:
          _old_child = dict(_c_props, tab_stops=list(_c_props.get("tab_stops", [])))  # Snapshot prior child props.
          _child_changed = False  # Track whether any inherited property changed on this child style.
          for _k in _inheritable_keys:
            if _old_parent.get(_k) != _new_parent.get(_k) and _c_props.get(_k) == _old_parent.get(_k):
              _val = _new_parent.get(_k)
              _c_props[_k] = list(_val) if _k == "tab_stops" else _val  # Copy updated parent property to child.
              _child_changed = True
          if _child_changed:
            _updated_styles.add(_c_name)  # Queue child style so paragraphs using it refresh in the document.
            _visited.add(_c_name)  # Prevent infinite loops if a circular based_on link ever occurs.
            _cascade_to_children(_c_name, _old_child, _c_props, _visited)  # Recursively update grandchild styles.
        _c_idx += 1
      _done = None
      return _done

    if not _is_new and _target_name is not None and _base_props is not None:
      _updated_styles.add(_target_name)  # Mark the directly edited style for paragraph diff updates.
      _old_target = _old_style_snapshots.get(_target_name, {})  # Fetch prior definition of edited style.
      _cascade_to_children(_target_name, _old_target, _base_props, set([_target_name]))  # Cascade to child styles.

    # Clean up any references to deleted styles in remaining style metadata.
    if _deleted_names:
      _idx = 0  # Scan remaining styles to clear deleted style links.
      while _idx < len(_working_styles):
        _s_name, _s_props = _working_styles[_idx]
        if _s_props.get("next_style") in _deleted_names:
          _s_props["next_style"] = DEFAULT_STYLE  # Reset broken next_style target back to Normal.
        if _s_props.get("based_on") in _deleted_names:
          _s_props["based_on"] = None  # Clear broken parent reference when parent style was deleted.
        _idx += 1

    self._model.styles = _working_styles  # Commit updated style list onto the document model.
    _new_style_map = {}  # Map style_name -> updated style dictionary for fast paragraph diff lookup.
    for _s_name, _s_props in self._model.styles:
      _new_style_map[_s_name] = _s_props  # Store committed style properties by name.
      if _s_name == DEFAULT_STYLE:
        self._model.default_font = _s_props.get("font", self._model.default_font)  # Sync default font with Normal.
        self._model.default_size = float(_s_props.get("size", self._model.default_size))  # Sync default size.

    def _apply_style_diff(_para, _old_p, _new_p):
      # Update paragraph and run attributes that changed in the style while keeping inline overrides intact.
      _para_keys = (
        "align", "left_indent", "right_indent", "first_indent",
        "space_before", "space_after", "line_spacing",
        "keep_next", "page_break_before", "list_style", "tab_stops"
      )  # Paragraph-level properties controlled by named styles.
      for _pk in _para_keys:
        if _old_p.get(_pk) != _new_p.get(_pk):
          _nv = _new_p.get(_pk)
          setattr(_para, _pk, list(_nv) if _pk == "tab_stops" else _nv)  # Apply updated paragraph property.
          if _pk == "list_style" and _nv == "none":
            _para.list_start = 1  # Reset sequence start when style disables list formatting.
      _run_keys = ("font", "size", "bold", "italic", "underline", "strike", "rgba")  # Character-level style keys.
      for _run in _para.runs:
        for _rk in _run_keys:
          if _old_p.get(_rk) != _new_p.get(_rk) and getattr(_run, _rk) == _old_p.get(_rk):
            setattr(_run, _rk, _new_p.get(_rk))  # Update run attribute only if it was not locally overridden.
      _para._normalize()  # Merge adjacent runs whose attributes are now identical.
      _done = None
      return _done

    # Update paragraphs affected by deletions, modifications, cascaded inheritance, or new style assignment.
    _p_idx = 0  # Walk every paragraph in self._model.paragraphs.
    while _p_idx < len(self._model.paragraphs):
      _para = self._model.paragraphs[_p_idx]
      _in_selection = (_start_pos[0] <= _p_idx <= _end_pos[0])  # True when paragraph lies inside active selection.
      if _para.style_name in _deleted_names:
        _para.style_name = None  # Detach deleted style while preserving existing paragraph formatting.
      elif _para.style_name in _updated_styles:
        _apply_style_diff(_para, _old_style_snapshots.get(_para.style_name, {}), _new_style_map[_para.style_name])
      elif _target_name is not None and _in_selection and (_is_new or _para.style_name is None):
        self._model._apply_named_style(_p_idx, _p_idx, _target_name)  # Assign new or edited style to selection.
      _p_idx += 1

    self._pending_style = None  # Clear any transient pending character style.
    self._pending_style_is_named = False  # Reset pending named style flag.
    self._rebuild_style_combo()  # Refresh toolbar Style dropdown with added/deleted styles.
    _bound_pos = _end_pos if _start_pos != _end_pos else None  # Preserve selection range when non-empty.
    self._sync_view_from_model(_start_pos, _bound_pos)  # Re-render document view with updated style definitions.
    self._textview.grab_focus()  # Return keyboard focus to the document editor.
    _result = None
    return _result

  def _confirm_discard(self):
    # Prompt to save unsaved changes without pre-selecting any default button.
    _proceed = True
    if self._model.modified:
      _dialog = Gtk.MessageDialog(
        transient_for=self,
        modal=True,
        message_type=Gtk.MessageType.WARNING,
        buttons=Gtk.ButtonsType.NONE,
        text="Save changes to document before closing?"
      )
      _dialog.add_button("Close without Saving", Gtk.ResponseType.NO)
      _dialog.add_button(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL)
      _dialog.add_button(Gtk.STOCK_SAVE, Gtk.ResponseType.YES)
      _action_area = _dialog.get_action_area()
      _action_area.set_layout(Gtk.ButtonBoxStyle.END)  # Keep standard button gaps instead of edge-to-edge expand.
      _action_area.set_spacing(10)  # Restore 10px spacing between action buttons.
      _action_area.set_margin_start(12)
      _action_area.set_margin_end(12)
      _action_area.set_margin_bottom(10)
      _message_area = _dialog.get_message_area()
      _message_area.set_can_focus(True)  # Allow the prompt label area to hold initial focus.
      _dialog.show_all()
      _message_area.grab_focus()  # Prevent Enter or Space from triggering Close without Saving by default.
      _response = _dialog.run()
      _dialog.destroy()
      if _response == Gtk.ResponseType.YES:
        _proceed = self._on_save(None)
      elif _response == Gtk.ResponseType.NO:
        _proceed = True
      else:
        _proceed = False
    _result = _proceed
    return _result

  def _create_format_toolbar(self):
    # Build the formatting toolbar (style, font, size, bullet | spacing | bold, italic, underscore | indent | align | colour).
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)
    # _toolbar.set_icon_size(Gtk.IconSize.LARGE_TOOLBAR)  # Commented out to use default size set in theme

    # Named paragraph style combo box populated in order from PARAGRAPH_STYLES.
    self._style_combo = Gtk.ComboBoxText()
    self._style_combo.set_size_request(140, -1)  # Lock minimum and natural width so hover CSS cannot resize it.
    for _cell in self._style_combo.get_cells():
      if isinstance(_cell, Gtk.CellRendererText):
        _cell.set_property("ellipsize", Pango.EllipsizeMode.END)  # Prevent long style names from inflating natural width.
    self._style_combo.set_tooltip_text("Paragraph Style")
    for _index, (_style_name, _style_props) in enumerate(PARAGRAPH_STYLES):
      self._style_combo.append_text(_style_name)
      if _style_name == DEFAULT_STYLE:
        self._style_combo.set_active(_index)
    self._style_combo.connect("changed", self._on_style_combo_changed)
    _tool_item_style = Gtk.ToolItem()
    _tool_item_style.add(self._style_combo)
    _toolbar.insert(_tool_item_style, -1)

    # Padding between style and font family dropdowns.
    _spacer_style = Gtk.SeparatorToolItem()
    _spacer_style.set_draw(False)
    _spacer_style.set_size_request(10, -1)  # Force 10px gap between style and font family dropdowns.
    _toolbar.insert(_spacer_style, -1)

    # Font family combo box populated from Pango system font families, excluding EXCLUDED_FONTS prefixes.
    self._font_combo = Gtk.ComboBoxText()
    self._font_combo.set_size_request(156, -1)  # Lock minimum and natural width so hover CSS cannot resize it.
    for _cell in self._font_combo.get_cells():
      if isinstance(_cell, Gtk.CellRendererText):
        _cell.set_property("ellipsize", Pango.EllipsizeMode.END)  # Prevent long font names from inflating natural width.
    _pango_context = self.get_pango_context()
    _excluded_prefixes = tuple(_prefix.lower() for _prefix in EXCLUDED_FONTS)  # Normalize excluded prefixes for case-insensitive matching.
    _families = []  # Collect available system font family names.
    for _family in _pango_context.list_families():
      _family_name = _family.get_name()
      if not _family_name.lower().startswith(_excluded_prefixes):
        _families.append(_family_name)  # Retain font families that do not match an excluded prefix.
    _families.sort()  # Sort font family names alphabetically for the dropdown list.
    if not _families:
      _families = ["Sans", "Serif", "Monospace"]  # Fall back to generic Pango font aliases if no system fonts remain.
    for _index, _name in enumerate(_families):
      self._font_combo.append_text(_name)  # Add font family name to the toolbar dropdown.
      if _name == self._model.default_font:
        self._font_combo.set_active(_index)  # Pre-select the document's default font family.
    if self._font_combo.get_active() < 0:
      self._font_combo.set_active(0)  # Ensure a valid initial selection if default_font is absent.
    self._font_combo.connect("changed", self._on_font_combo_changed)
    _tool_item_font = Gtk.ToolItem()
    _tool_item_font.add(self._font_combo)
    _toolbar.insert(_tool_item_font, -1)

    # Padding
    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(10, -1)  # Force 10px gap between font family and size dropdowns.
    _toolbar.insert(_spacer_font, -1)

    # Font point-size combo box.
    self._size_combo = Gtk.ComboBoxText()
    self._size_combo.set_size_request(56, -1)  # Lock width so hover CSS cannot shrink it.
    _sizes = ["8", "9", "10", "11", "12", "14", "16", "18", "20", "22", "24", "26", "28", "36", "48", "72"]
    for _index, _size in enumerate(_sizes):
      self._size_combo.append_text(_size)
      if float(_size) == self._model.default_size:
        self._size_combo.set_active(_index)
    if self._size_combo.get_active() < 0:
      self._size_combo.set_active(3)
    self._size_combo.connect("changed", self._on_size_combo_changed)
    _tool_item_size = Gtk.ToolItem()
    _tool_item_size.add(self._size_combo)
    _toolbar.insert(_tool_item_size, -1)

    # Padding
    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(10, -1)  # Force 10px gap between font size and list dropdowns.
    _toolbar.insert(_spacer_font, -1)

    # Compact list style combo box placed after font size.
    self._list_combo = self._build_list_style_combo()
    self._list_combo.set_tooltip_text("List Style")
    self._list_combo.connect("changed", self._on_list_combo_changed)
    _tool_item_list = Gtk.ToolItem()
    _tool_item_list.add(self._list_combo)
    _toolbar.insert(_tool_item_list, -1)

    # Separator with padding
    _spacer_indent_before = Gtk.SeparatorToolItem()
    _spacer_indent_before.set_draw(False)
    _spacer_indent_before.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_before, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_indent_after = Gtk.SeparatorToolItem()
    _spacer_indent_after.set_draw(False)
    _spacer_indent_after.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_after, -1)

    # Mutually exclusive paragraph line-spacing radio buttons (Single, 1.5, Double) placed before Bold.
    self._spacing_buttons = {}
    _spacing_group = None
    for _spacing_val, _tip in [
      (240, "Single Line Spacing"),
      (360, "1.5 Line Spacing"),
      (480, "Double Line Spacing")
    ]:
      _spacing_btn = Gtk.RadioToolButton(group=_spacing_group)
      if _spacing_group is None:
        _spacing_group = _spacing_btn
      _spacing_btn.set_icon_widget(Gtk.Image.new_from_pixbuf(self._make_line_spacing_icon(_spacing_val)))
      _spacing_btn.set_label(_tip)
      _spacing_btn.set_tooltip_text(_tip)
      _spacing_btn.connect(
        "toggled", lambda _widget, _val=_spacing_val: self._on_line_spacing_toggled(_widget, _val)
      )  # Apply chosen line spacing across selected paragraphs.
      self._spacing_buttons[_spacing_val] = _spacing_btn
      _toolbar.insert(_spacing_btn, -1)

    # Separator with padding before character formatting toggles.
    _spacer_indent_before = Gtk.SeparatorToolItem()
    _spacer_indent_before.set_draw(False)
    _spacer_indent_before.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_before, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_indent_after = Gtk.SeparatorToolItem()
    _spacer_indent_after.set_draw(False)
    _spacer_indent_after.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_after, -1)

    # Bold, italic, and underline toggle buttons.
    self._button_bold = Gtk.ToggleToolButton()
    self._button_bold.set_icon_name("format-text-bold")
    self._button_bold.set_label("Bold")
    self._button_bold.set_tooltip_text("Bold")
    self._button_bold.connect("toggled", lambda _widget: self._toggle_char_attr("bold", _widget.get_active()))
    _toolbar.insert(self._button_bold, -1)

    self._button_italic = Gtk.ToggleToolButton()
    self._button_italic.set_icon_name("format-text-italic")
    self._button_italic.set_label("Italic")
    self._button_italic.set_tooltip_text("Italic")
    self._button_italic.connect("toggled", lambda _widget: self._toggle_char_attr("italic", _widget.get_active()))
    _toolbar.insert(self._button_italic, -1)

    self._button_underline = Gtk.ToggleToolButton()
    self._button_underline.set_icon_name("format-text-underline")
    self._button_underline.set_label("Underline")
    self._button_underline.set_tooltip_text("Underline")
    self._button_underline.connect("toggled", lambda _widget: self._toggle_char_attr("underline", _widget.get_active()))
    _toolbar.insert(self._button_underline, -1)

    # Separator with padding
    _spacer_indent_before = Gtk.SeparatorToolItem()
    _spacer_indent_before.set_draw(False)
    _spacer_indent_before.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_before, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_indent_after = Gtk.SeparatorToolItem()
    _spacer_indent_after.set_draw(False)
    _spacer_indent_after.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_indent_after, -1)

    # Decrease and increase paragraph indentation buttons (720 twips / 0.5 inch step).
    self._button_indent_less = Gtk.ToolButton()
    self._button_indent_less.set_icon_name("format-indent-less")
    self._button_indent_less.set_label("Decrease Indent")
    self._button_indent_less.set_tooltip_text("Decrease Indent")
    self._button_indent_less.connect("clicked", lambda _widget: self._step_paragraph_indent(-360))  # Step in 0.25" increments.
    _toolbar.insert(self._button_indent_less, -1)

    self._button_indent_more = Gtk.ToolButton()
    self._button_indent_more.set_icon_name("format-indent-more")
    self._button_indent_more.set_label("Increase Indent")
    self._button_indent_more.set_tooltip_text("Increase Indent")
    self._button_indent_more.connect("clicked", lambda _widget: self._step_paragraph_indent(360))  # Step in 0.25" increments.
    _toolbar.insert(self._button_indent_more, -1)

    # Separator with padding
    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    # Mutually exclusive paragraph alignment radio buttons (Left, Center, Right, Justify).
    self._align_buttons = {}
    _group = None
    for _align, _icon, _tip in [
      ("left", "format-justify-left", "Align Left"),
      ("center", "format-justify-center", "Center"),
      ("right", "format-justify-right", "Align Right"),
      ("justify", "format-justify-fill", "Justify")
    ]:
      # Chain each radio tool button into the same group so only one alignment is active at a time.
      _radio_button = Gtk.RadioToolButton(group=_group)
      if _group is None:
        _group = _radio_button
      _radio_button.set_icon_name(_icon)
      _radio_button.set_label(_tip)
      _radio_button.set_tooltip_text(_tip)
      # Bind _align via default argument so each lambda captures its own alignment keyword.
      _radio_button.connect("toggled", lambda _widget, _align_code=_align: self._on_align_toggled(_widget, _align_code))
      self._align_buttons[_align] = _radio_button
      _toolbar.insert(_radio_button, -1)

    # Separator with padding
    _spacer_color_before = Gtk.SeparatorToolItem()
    _spacer_color_before.set_draw(False)
    _spacer_color_before.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_color_before, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_color_after = Gtk.SeparatorToolItem()
    _spacer_color_after.set_draw(False)
    _spacer_color_after.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_color_after, -1)

    # Text colour chooser button placed at the end of the formatting toolbar.
    self._current_rgba = Gdk.RGBA()
    self._current_rgba.red, self._current_rgba.green, self._current_rgba.blue, self._current_rgba.alpha = (0.0, 0.0, 0.0, 1.0)
    self._button_color = Gtk.ToolButton()
    self._button_color.set_icon_name("gtk-select-color")
    self._button_color.set_label("Colour")
    self._button_color.set_tooltip_text("Colour")
    self._button_color.connect("clicked", self._on_color_button_clicked)
    _toolbar.insert(self._button_color, -1)

    _result = _toolbar
    return _result

  def _create_menubar(self):
    # Build the menu bar (File, Edit, Search, View, Format, Tools, Help)
    # with optional desktop menu icons.
    _menubar = Gtk.MenuBar()

    # File menu: New, Open, Save, Save As, Page Setup, Print, Exit.
    _file_menu = Gtk.Menu()
    _file_item = Gtk.MenuItem.new_with_mnemonic("_File")
    _file_item.set_submenu(_file_menu)
    for _label, _icon, _accel, _callback in [
      ("_New", "document-new", "<Control>n", self._on_new),
      ("_Open...", "document-open", "<Control>o", self._on_open),
      ("_Save", "document-save", "<Control>s", self._on_save),
      ("Save _As...", "document-save-as", None, self._on_save_as),
      (None, None, None, None),
      ("Page Set_up...", "document-page-setup", None, self._on_page_dialog),
      ("_Print...", "document-print", "<Control>p", self._on_print),
      (None, None, None, None),
      ("_Quit", "application-exit", "<Control>q", self._on_quit)
    ]:
      if _label is None:
        _file_menu.append(Gtk.SeparatorMenuItem())
      else:
        _menu_item = self._make_menu_item(_label, _icon, _accel)
        _menu_item.connect("activate", _callback)
        _file_menu.append(_menu_item)
    _menubar.append(_file_item)

    # Edit menu: Undo, Redo | Cut, Copy, Paste, Paste Unformatted | Select All.
    _edit_menu = Gtk.Menu()
    _edit_item = Gtk.MenuItem.new_with_mnemonic("_Edit")
    _edit_item.set_submenu(_edit_menu)
    for _label, _icon, _accel, _callback in [
      ("_Undo", "edit-undo", "<Control>z", self._on_undo),
      ("_Redo", "edit-redo", "<Control>y", self._on_redo),
      (None, None, None, None),
      ("Cu_t", "edit-cut", "<Control>x", self._on_cut),
      ("_Copy", "edit-copy", "<Control>c", self._on_copy),
      ("_Paste", "edit-paste", "<Control>v", self._on_paste),
      ("Paste _Unformatted", "edit-paste", "<Control><Shift>v", self._on_paste_text),
      (None, None, None, None),
      ("Select _All", "edit-select-all", "<Control>a", self._on_select_all)
    ]:
      if _label is None:
        _edit_menu.append(Gtk.SeparatorMenuItem())
      else:
        _menu_item = self._make_menu_item(_label, _icon, _accel)
        _menu_item.connect("activate", _callback)
        if _label == "_Undo":
          self._menu_undo = _menu_item
          _menu_item.set_sensitive(False)
        elif _label == "_Redo":
          self._menu_redo = _menu_item
          _menu_item.set_sensitive(False)
        _edit_menu.append(_menu_item)
    _menubar.append(_edit_item)

    # Search menu: Find..., Find Next, Find Previous | Replace...
    _search_menu = Gtk.Menu()
    _search_item = Gtk.MenuItem.new_with_mnemonic("_Search")
    _search_item.set_submenu(_search_menu)
    for _label, _icon, _accel, _callback in [
      ("_Find...", "edit-find", "<Control>f", self._on_find_dialog),
      (
        "Find _Next", "go-next", "<Control>g",
        lambda _widget: (
          self._find_step(
            self._last_search, 1, self,
            getattr(self, "_last_case_sensitive", False)
          )
          if self._last_search
          else self._on_find_dialog(_widget)
        )
      ),
      (
        "Find _Previous", "go-previous", "<Control><Shift>g",
        lambda _widget: (
          self._find_step(
            self._last_search, -1, self,
            getattr(self, "_last_case_sensitive", False)
          )
          if self._last_search
          else self._on_find_dialog(_widget)
        )
      ),
      (None, None, None, None),
      ("_Replace...", "edit-find-replace", "<Control>h", self._on_replace_dialog)
    ]:
      if _label is None:
        _search_menu.append(Gtk.SeparatorMenuItem())
      else:
        _menu_item = self._make_menu_item(_label, _icon, _accel)
        _menu_item.connect("activate", _callback)
        _search_menu.append(_menu_item)
    _menubar.append(_search_item)

    # View menu: Toolbar, Format Bar, Ruler (keep native CheckMenuItem checkmarks).
    _view_menu = Gtk.Menu()
    _view_item = Gtk.MenuItem.new_with_mnemonic("_View")
    _view_item.set_submenu(_view_menu)
    _check_toolbar = Gtk.CheckMenuItem.new_with_mnemonic("_Toolbar")
    _check_toolbar.set_active(True)
    _check_toolbar.connect("toggled", lambda _widget: self._toolbar.set_visible(_widget.get_active()))
    _view_menu.append(_check_toolbar)
    _check_format_toolbar = Gtk.CheckMenuItem.new_with_mnemonic("_Format Bar")
    _check_format_toolbar.set_active(True)
    _check_format_toolbar.connect("toggled", lambda _widget: self._format_toolbar.set_visible(_widget.get_active()))
    _view_menu.append(_check_format_toolbar)
    _check_ruler = Gtk.CheckMenuItem.new_with_mnemonic("_Ruler")
    _check_ruler.set_active(True)
    _check_ruler.connect("toggled", lambda _widget: self._ruler_bar.set_visible(_widget.get_active()))
    _view_menu.append(_check_ruler)
    _check_hidden = Gtk.CheckMenuItem.new_with_mnemonic("Show _Hidden Text")
    _check_hidden.set_active(False)
    _check_hidden.connect("toggled", self._on_toggle_show_hidden)
    _view_menu.append(_check_hidden)

    _menubar.append(_view_item)

    # Format menu: Font, Paragraph, Tabs, Style, Bullets and Numbering (reuse 16x16 list pixbuf).
    _format_menu = Gtk.Menu()
    _format_item = Gtk.MenuItem.new_with_mnemonic("F_ormat")
    _format_item.set_submenu(_format_menu)
    _list_pix = self._make_list_icon("dec").scale_simple(16, 16, GdkPixbuf.InterpType.BILINEAR)
    for _label, _icon, _callback in [
      ("_Font...", "preferences-desktop-font", self._on_font_dialog),
      ("_Paragraph...", "format-justify-left", self._on_paragraph_dialog),
      ("_Tabs...", "format-indent-more", self._on_tabs_dialog),
      ("_Style...", "gtk-select-font", self._on_style_dialog),
      ("_Bullets and Numbering...", _list_pix, self._on_list_dialog)
    ]:
      _menu_item = self._make_menu_item(_label, _icon, None)
      _menu_item.connect("activate", _callback)
      _format_menu.append(_menu_item)
    _menubar.append(_format_item)

    # Tools menu: Spellcheck, Spellcheck Language.
    _tools_menu = Gtk.Menu()
    _tools_item = Gtk.MenuItem.new_with_mnemonic("_Tools")
    _tools_item.set_submenu(_tools_menu)
    self._menu_spellcheck = Gtk.CheckMenuItem.new_with_mnemonic("Spell_check")
    self._menu_spellcheck.set_active(False)
    self._menu_spellcheck.set_sensitive(False)
    self._menu_spellcheck.connect(
      "toggled", lambda _widget: self._set_spellcheck_enabled(_widget.get_active())
    )
    _tools_menu.append(self._menu_spellcheck)

    _lang_submenu = Gtk.Menu()
    self._menu_spell_lang_item = Gtk.MenuItem.new_with_mnemonic("_Language")
    self._menu_spell_lang_item.set_submenu(_lang_submenu)
    self._menu_spell_lang_item.set_sensitive(False)
    self._spell_lang_items = {}
    if _GTKSPELL_AVAILABLE and GtkSpell is not None:
      try:
        _avail_langs = sorted(list(GtkSpell.Checker.get_language_list()))
      except Exception:
        _avail_langs = []
      _radio_group = []
      for _lang_code in _avail_langs:
        try:
          _lang_label = GtkSpell.Checker.decode_language_code(_lang_code) or _lang_code
        except Exception:
          _lang_label = _lang_code
        _radio_item = Gtk.RadioMenuItem.new_with_label(_radio_group, _lang_label)
        _radio_group = _radio_item.get_group()
        _radio_item.connect("toggled", self._on_spell_language_selected, _lang_code)
        _lang_submenu.append(_radio_item)
        self._spell_lang_items[_lang_code] = _radio_item
    _tools_menu.append(self._menu_spell_lang_item)
    _menubar.append(_tools_item)

    # Help menu: About.
    _help_menu = Gtk.Menu()
    _help_item = Gtk.MenuItem.new_with_mnemonic("_Help")
    _help_item.set_submenu(_help_menu)
    _menu_item_about = self._make_menu_item("_About", "help-about", None)
    _menu_item_about.connect("activate", self._on_about_dialog)
    _help_menu.append(_menu_item_about)
    _menubar.append(_help_item)

    _result = _menubar
    return _result

  def _create_toolbar(self):
    # Build the standard toolbar and let the active GTK3 theme determine its icon size.
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)

    # Resolve the active theme's toolbar pixel size for scaling custom icons consistently.
    _icon_size = _toolbar.get_icon_size()
    if not isinstance(_icon_size, Gtk.IconSize) or _icon_size == Gtk.IconSize.INVALID:
      _icon_size = Gtk.IconSize.LARGE_TOOLBAR
    _lookup = Gtk.icon_size_lookup(_icon_size)
    if isinstance(_lookup, tuple) and len(_lookup) >= 2 and _lookup[0]:
      self._toolbar_pixel_size = max(16, int(_lookup[1]))
    else:
      self._toolbar_pixel_size = 24

    # Populate primary action buttons with labels so narrow-window overflow menus stay readable.
    for _icon, _tip, _callback in [
      ("document-new", "New", self._on_new),
      ("document-open", "Open", self._on_open),
      ("document-save", "Save", self._on_save),
      ("document-print", "Print", self._on_print),
      (None, None, None),
      ("edit-undo", "Undo", self._on_undo),
      ("edit-redo", "Redo", self._on_redo),
      (None, None, None),
      ("edit-cut", "Cut", self._on_cut),
      ("edit-copy", "Copy", self._on_copy),
      ("edit-paste", "Paste", self._on_paste),
      (None, None, None),
      ("edit-find", "Find", self._on_find_dialog)
    ]:
      if _icon is None:
        _spacer_item = Gtk.SeparatorToolItem()
        _spacer_item.set_draw(False)
        _spacer_item.set_size_request(5, -1)  # Force 5px gap before vertical bar.
        _toolbar.insert(_spacer_item, -1)

        _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical separator bar.

        _spacer_item = Gtk.SeparatorToolItem()
        _spacer_item.set_draw(False)
        _spacer_item.set_size_request(5, -1)  # Force 5px gap after vertical bar.
        _toolbar.insert(_spacer_item, -1)
      else:
        _button = Gtk.ToolButton()
        _button.set_icon_name(_icon)
        _button.set_label(_tip)  # Provide label for Gtk.Toolbar overflow popup menu.
        _button.set_tooltip_text(_tip)
        _button.connect("clicked", _callback)
        if _icon == "edit-undo":
          self._button_undo = _button  # Keep reference to toggle sensitivity when undo stack changes.
          _button.set_sensitive(False)
        elif _icon == "edit-redo":
          self._button_redo = _button  # Keep reference to toggle sensitivity when redo stack changes.
          _button.set_sensitive(False)
        _toolbar.insert(_button, -1)

    _result = _toolbar
    return _result

  def _draw_indent_markers(self, _cairo_context, _band_top, _band_bottom, _printable_start, _printable_end, _active_para):
    #  Draw WordPad-style first-line, hanging, left-indent, and right-indent markers along the ruler band.
    _result = None  # Initialize single-exit return value.
    _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to 96-DPI screen pixels.
    _is_list = (_active_para.list_style != "none")  # True when active paragraph uses bullet or number markers.
    _left_twips = int(getattr(_active_para, "left_indent", 0))  # Read active left indent in twips.
    _first_twips = int(getattr(_active_para, "first_indent", 0))  # Read active first-line indent offset in twips.
    _right_twips = int(getattr(_active_para, "right_indent", 0))  # Read active right indent in twips.

    # Override marker positions from live drag state while dragging an indent marker.
    _drag_state = getattr(self, "_ruler_drag", None)
    if _drag_state is not None and _drag_state.get("kind") == "indent":
      _marker_kind = _drag_state.get("marker", "")
      if _marker_kind in ("left", "hanging"):
        _left_twips = _drag_state["left_twips"]
        _first_twips = _drag_state["first_twips"]
      elif _marker_kind == "first":
        _first_twips = _drag_state["first_twips"]
      elif _marker_kind == "right":
        _right_twips = _drag_state["right_twips"]

    # Compute screen X coordinates for the four WordPad-style indent controls.
    if _is_list:
      _body_x = _printable_start + (float(720 + _left_twips) * _pixels_per_twip)  # List body left edge.
      _first_x = _printable_start + (float(360 + _left_twips + _first_twips) * _pixels_per_twip)  # List marker edge.
    else:
      _body_x = _printable_start + (float(_left_twips) * _pixels_per_twip)  # Normal paragraph left edge.
      _first_x = _printable_start + (float(_left_twips + _first_twips) * _pixels_per_twip)  # First-line edge.
    _right_x = _printable_end - (float(_right_twips) * _pixels_per_twip)  # Paragraph right margin edge.

    def _fill_and_stroke_marker():
      #  Fill the active marker path light off-white and outline it in dark charcoal.
      _paint_result = None  # Initialize single-exit return value.
      _cairo_context.set_source_rgb(0.96, 0.96, 0.96)  # Fill marker body crisp off-white.
      _cairo_context.fill_preserve()
      _cairo_context.set_source_rgb(0.12, 0.12, 0.12)  # Stroke sharp 1-pixel charcoal border.
      _cairo_context.set_line_width(1.0)
      _cairo_context.stroke()
      return _paint_result

    _cairo_context.save()
    _half_w = 4.5  # Half-width of each 9-pixel wide marker body.

    # Paint top downward pentagon for First-Line Indent at _first_x.
    _top_y = round(_band_top) - 1.5  # Extend slightly above top ruler border like WordPad/LibreOffice.
    _fx = round(_first_x) + 0.5  # Snap apex to half-pixel grid for crisp vertical edges.
    _cairo_context.move_to(_fx - _half_w, _top_y)
    _cairo_context.line_to(_fx + _half_w, _top_y)
    _cairo_context.line_to(_fx + _half_w, _top_y + 4.0)
    _cairo_context.line_to(_fx, _top_y + 8.5)
    _cairo_context.line_to(_fx - _half_w, _top_y + 4.0)
    _cairo_context.close_path()
    _fill_and_stroke_marker()

    # Paint bottom-left rectangular base block (Left Indent) + upward pentagon (Hanging Indent) at _body_x.
    _bot_y = round(_band_bottom) + 1.5  # Extend slightly below bottom ruler border like WordPad/LibreOffice.
    _bx = round(_body_x) + 0.5  # Snap apex to half-pixel grid for crisp vertical edges.
    _cairo_context.rectangle(_bx - _half_w, _bot_y - 3.5, _half_w * 2.0, 3.5)  # Bottom rectangular Left Indent block.
    _fill_and_stroke_marker()
    _cairo_context.move_to(_bx, _bot_y - 11.5)  # Upward-pointing Hanging Indent pentagon apex.
    _cairo_context.line_to(_bx + _half_w, _bot_y - 7.0)
    _cairo_context.line_to(_bx + _half_w, _bot_y - 3.5)
    _cairo_context.line_to(_bx - _half_w, _bot_y - 3.5)
    _cairo_context.line_to(_bx - _half_w, _bot_y - 7.0)
    _cairo_context.close_path()
    _fill_and_stroke_marker()

    # Paint bottom-right upward pentagon at _right_x matching the full 11.5-pixel height of the left markers.
    _rx = round(_right_x) + 0.5  # Snap apex to half-pixel grid for crisp vertical edges.
    _cairo_context.move_to(_rx, _bot_y - 11.5)  # Match top apex height of left-hand Hanging Indent marker.
    _cairo_context.line_to(_rx + _half_w, _bot_y - 7.0)
    _cairo_context.line_to(_rx + _half_w, _bot_y)
    _cairo_context.line_to(_rx - _half_w, _bot_y)
    _cairo_context.line_to(_rx - _half_w, _bot_y - 7.0)
    _cairo_context.close_path()
    _fill_and_stroke_marker()

    _cairo_context.restore()
    return _result

  def _draw_ruler_bar(self, _widget, _cairo_context):
    #  Draw the horizontal ruler with active tab-alignment indicator, tick marks, tab stops, and indent markers.
    _result = False  # Initialize single-exit return value.
    _alloc = _widget.get_allocation()  # Query current ruler widget dimensions in pixels.
    _bar_width = float(_alloc.width)  # Total ruler bar width in pixels.
    _bar_height = float(_alloc.height)  # Total ruler bar height in pixels.

    # Paint ruler bar background matching the window chrome.
    _cairo_context.set_source_rgb(0.92, 0.92, 0.92)
    _cairo_context.rectangle(0.0, 0.0, _bar_width, _bar_height)
    _cairo_context.fill()

    _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to 96-DPI screen pixels.
    _sheet_left, _sheet_width, _printable_start, _printable_end, _active_para = self._ruler_geometry(_widget)

    _band_top = 4.0  # Top Y coordinate of the ruler scale band in pixels.
    _band_height = max(12.0, _bar_height - 8.0)  # Vertical height of the ruler scale band.
    _band_bottom = _band_top + _band_height  # Bottom Y coordinate of the ruler scale band.

    # Shade left and right page margins light grey and printable area crisp white.
    _cairo_context.set_source_rgb(0.82, 0.82, 0.82)
    _cairo_context.rectangle(_sheet_left, _band_top, _sheet_width, _band_height)
    _cairo_context.fill()
    _cairo_context.set_source_rgb(1.0, 1.0, 1.0)
    _cairo_context.rectangle(_printable_start, _band_top, _printable_end - _printable_start, _band_height)
    _cairo_context.fill()

    # Draw subtle border around the ruler band.
    _cairo_context.set_source_rgb(0.60, 0.60, 0.60)
    _cairo_context.set_line_width(1.0)
    _cairo_context.rectangle(_sheet_left + 0.5, _band_top + 0.5, max(0.0, _sheet_width - 1.0), _band_height - 1.0)
    _cairo_context.stroke()

    # Draw 1/8-inch ticks and inch numerals measured from the left printable margin.
    _cairo_context.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    _cairo_context.set_font_size(9.0)
    _max_twips = int(max(0, self._model.paper_width - self._model.margin_left))  # Maximum visible scale span in twips.
    _tick_twips = 180  # Step across the ruler in 1/8-inch (180-twip) increments.
    while _tick_twips <= _max_twips:
      _tick_x = round(_printable_start + (float(_tick_twips) * _pixels_per_twip)) + 0.5  # Snap tick to pixel grid.
      if _tick_twips % 1440 == 0:
        _inch_label = format(_tick_twips // 1440, "d")  # Format whole-inch label numeral.
        _extents = _cairo_context.text_extents(_inch_label)  # Measure label width to center over the inch mark.
        _cairo_context.set_source_rgb(0.20, 0.20, 0.20)
        _cairo_context.move_to(_tick_x - (_extents.width / 2.0), _band_top + (_band_height / 2.0) + 3.0)
        _cairo_context.show_text(_inch_label)
      elif _tick_twips % 720 == 0:
        _cairo_context.set_source_rgb(0.35, 0.35, 0.35)
        _cairo_context.move_to(_tick_x, _band_top + 4.0)  # Draw medium half-inch tick mark.
        _cairo_context.line_to(_tick_x, _band_bottom - 4.0)
        _cairo_context.stroke()
      else:
        _cairo_context.set_source_rgb(0.45, 0.45, 0.45)
        _cairo_context.move_to(_tick_x, _band_bottom - 5.0)  # Draw short eighth-inch tick mark at bottom edge.
        _cairo_context.line_to(_tick_x, _band_bottom - 1.0)
        _cairo_context.stroke()
      _tick_twips += 180

    # Render active paragraph tab stops (and any live drag preview stop) as Left markers along the ruler.
    _drag_state = getattr(self, "_ruler_drag", None)  # Inspect active ruler drag state if dragging.
    _displayed_stops = list(getattr(_active_para, "tab_stops", []))  # Copy active paragraph custom tab stops.
    if _drag_state is not None and _drag_state.get("kind", "tab") == "tab":
      _orig_index = _drag_state.get("index", -1)  # Index of tab stop being dragged, or -1 if new.
      if 0 <= _orig_index < len(_displayed_stops):
        _displayed_stops.pop(_orig_index)  # Remove original stop position while previewing dragged stop.
      if not _drag_state.get("torn_off", False):
        _displayed_stops.append((_drag_state["pos_twips"], _drag_state.get("align", "left")))  # Add live preview.
    for _stop_twips, _stop_align in _displayed_stops:
      _stop_x = _printable_start + (float(_stop_twips) * _pixels_per_twip)  # Convert stop twips to screen pixels.
      self._draw_tab_glyph(_cairo_context, _stop_x, _band_bottom - 2.0, _stop_align)  # Paint tab stop marker.

    # Render first-line, left-indent, and right-indent triangles along the ruler band.
    self._draw_indent_markers(_cairo_context, _band_top, _band_bottom, _printable_start, _printable_end, _active_para)

    # Paint the active tab-alignment selector box on the far left of the ruler bar.
    _btn_x = 4.0  # Left edge of tab-alignment indicator box.
    _btn_y = _band_top  # Top edge aligned with the ruler scale band.
    _btn_size = _band_height  # Square box height matching the ruler band.
    _cairo_context.set_source_rgb(0.96, 0.96, 0.96)
    _cairo_context.rectangle(_btn_x, _btn_y, _btn_size, _btn_size)
    _cairo_context.fill()
    _cairo_context.set_source_rgb(0.55, 0.55, 0.55)
    _cairo_context.rectangle(_btn_x + 0.5, _btn_y + 0.5, _btn_size - 1.0, _btn_size - 1.0)
    _cairo_context.stroke()
    _active_align = getattr(self, "_ruler_tab_align", "left")  # Only left align supported.
    self._draw_tab_glyph(_cairo_context, _btn_x + (_btn_size / 2.0) - 1.0, _btn_y + _btn_size - 5.0, _active_align)

    # Draw bottom separator line beneath the ruler bar.
    _cairo_context.set_source_rgb(0.68, 0.68, 0.68)
    _cairo_context.move_to(0.0, _bar_height - 0.5)
    _cairo_context.line_to(_bar_width, _bar_height - 0.5)
    _cairo_context.stroke()
    return _result

  def _deserialize_rtf(self, _rtf_text):
    # Parse RTF text, tables, lists, indentation, and formatting into the document model.
    if isinstance(_rtf_text, bytes):
      _rtf_text = _rtf_text.decode("latin-1", "replace")  # Decode raw RTF bytes using single-byte Latin-1 mapping.
    self._model._clear()  # Reset document model, geometry, and styles before parsing.
    self._model.paragraphs = [_paragraph(_style_name=None)]  # Start with an unstyled initial paragraph.
    _state = {
      "font": self._model.default_font, "size": self._model.default_size,
      "bold": False, "italic": False, "underline": False, "strike": False,
      "hidden": False, "rgba": None,
      "script": "normal", "align": "left", "left_indent": 0, "first_indent": 0,
      "style_name": None,
      "in_header": True, "skip_chars": 0, "uc": 1, "extra_tags": {}, "para_extra": {}, "header_extra": {}
    }  # Track active character and paragraph state across nested brace groups.
    _stack = []  # Stack of saved _state dictionaries for nested RTF brace groups.
    _font_map = {}  # Map RTF \fN font indices to font family names.
    _color_map = {}  # Map RTF \cfN colour indices to RGBA tuples.
    _style_map = {}  # Map RTF \sN stylesheet indices to style names.
    _ls_map = {}  # Map RTF \lsN list override indices to (list_style, list_start, marker_style).
    _list_table_body = ""  # Raw \listtable group body if encountered before \fonttbl or \colortbl.
    _override_table_body = ""  # Raw \listoverridetable group body for deferred list resolution.
    _header_groups = []  # Preserved unknown header destination groups for round-trip fidelity.
    _length = len(_rtf_text)  # Total character length of the input RTF stream.
    _index = 0  # Current character cursor within _rtf_text.
    while _index < _length:
      _char = _rtf_text[_index]  # Inspect current character at parser cursor.
      if _char == "{":
        _sub_end = self._find_rtf_group_end(_rtf_text, _index)  # Locate matching closing brace for this group.
        _group_body = _rtf_text[_index + 1:_sub_end]  # Extract inner group text without outer braces.
        _stripped = _group_body.lstrip()  # Trim leading whitespace to identify destination control words.
        if _stripped.startswith("\\fonttbl"):
          _font_map = self._parse_rtf_font_table(_group_body)  # Parse document font table entries.
          if _list_table_body or _override_table_body:
            _ls_map = self._parse_rtf_list_tables(_list_table_body, _override_table_body, _font_map, _color_map)
          _index = _sub_end + 1  # Advance cursor past the closing brace of \fonttbl.
        elif _stripped.startswith("\\colortbl"):
          _color_map = self._parse_rtf_color_table(_group_body)  # Parse document colour table entries.
          if _list_table_body or _override_table_body:
            _ls_map = self._parse_rtf_list_tables(_list_table_body, _override_table_body, _font_map, _color_map)
          _index = _sub_end + 1  # Advance cursor past the closing brace of \colortbl.
        elif _stripped.startswith("\\stylesheet"):
          _style_map = self._parse_rtf_stylesheet(_group_body, _font_map, _color_map)  # Parse document stylesheet.
          _index = _sub_end + 1  # Advance cursor past the closing brace of \stylesheet.
        elif _stripped.startswith("\\*\\listtable") or _stripped.startswith("\\listtable"):
          _list_table_body = _group_body  # Retain raw \listtable body for list override mapping.
          _ls_map = self._parse_rtf_list_tables(_list_table_body, _override_table_body, _font_map, _color_map)
          _index = _sub_end + 1  # Advance cursor past the closing brace of \listtable.
        elif _stripped.startswith("\\*\\listoverridetable") or _stripped.startswith("\\listoverridetable"):
          _override_table_body = _group_body  # Retain raw \listoverridetable body for list resolution.
          _ls_map = self._parse_rtf_list_tables(_list_table_body, _override_table_body, _font_map, _color_map)
          _index = _sub_end + 1  # Advance cursor past the closing brace of \listoverridetable.
        elif _stripped.startswith("\\pntext"):
          _para = self._model.paragraphs[-1]  # Target active paragraph for legacy \pntext fallback.
          if _para.list_style == "none":
            _numbering_style, _numbering_start = self._infer_list_from_number_text(_group_body)
            if _numbering_style is not None:
              _para.list_style, _para.list_start = _numbering_style, _numbering_start  # Apply inferred list format.
              if _state.get("left_indent", 0) == 0 and len(self._model.paragraphs) > 1:
                if self._model.paragraphs[-2].list_style != "none":
                  _state["left_indent"] = 720  # Default to 0.5-inch list indent when continuing a list block.
          _index = _sub_end + 1  # Advance cursor past the closing brace of \pntext.
        elif _stripped.startswith("\\*\\pn") or _stripped.startswith("\\pn"):
          _numbering_info = self._parse_rtf_numbering_group(_group_body, _font_map, _color_map)
          if _numbering_info[0] is not None:
            _para = self._model.paragraphs[-1]  # Target active paragraph for \pn numbering metadata.
            if _para.list_style == "none":
              _para.list_style, _para.list_start, _para.list_marker_style = _numbering_info  # Apply \pn list info.
            elif _para.list_marker_style is None and _numbering_info[2] is not None:
              _para.list_marker_style = _numbering_info[2]  # Preserve explicit marker font/colour styling.
          _index = _sub_end + 1  # Advance cursor past the closing brace of \pn.
        elif self._skip_group(_stripped):
          _index = _sub_end + 1  # Skip non-text picture, metafile, field-instruction, or object destination group.
        elif _stripped.startswith("\\*\\") or _stripped.startswith("\\info"):
          if _state.get("in_header", False) and not _stripped.startswith("\\*\\generator"):
            _header_groups.append(_rtf_text[_index:_sub_end + 1])  # Preserve document metadata groups in header.
          _index = _sub_end + 1  # Advance cursor past the ignorable destination group.
        else:
          _saved = dict(_state)  # Snapshot current parser state before entering nested group.
          _saved["extra_tags"] = dict(_state.get("extra_tags", {}))  # Copy inline extra tags dictionary.
          _saved["para_extra"] = dict(_state.get("para_extra", {}))  # Copy paragraph extra tags dictionary.
          _stack.append(_saved)  # Push saved state onto group stack.
          _index += 1  # Step inside opening brace.
      elif _char == "}":
        if len(_stack) > 0:
          _restored = _stack.pop()  # Restore enclosing group formatting state on closing brace.
          _restored["in_header"] = _state["in_header"]  # Keep header-phase transition monotonic across groups.
          _restored["header_extra"] = _state.get("header_extra", {})  # Retain collected header tags.
          _state = _restored  # Activate restored parser state.
        _index += 1  # Advance past closing brace.
      elif _char == "\\":
        _index += 1  # Step past the leading backslash character.
        if _index < _length:
          _next = _rtf_text[_index]  # Inspect character immediately following the backslash.
          if _next in ("\\", "{", "}"):
            if _state.get("skip_chars", 0) > 0:
              _state["skip_chars"] -= 1  # Consume escaped character as Unicode fallback skip.
            else:
              _state["in_header"] = False  # Exit header phase on literal escaped delimiter.
              self._append_rtf_char(_next, _state)  # Emit literal backslash or brace character.
            _index += 1  # Advance past escaped delimiter.
          elif _next == "'":
            if _index + 2 < _length:
              _hex = _rtf_text[_index + 1:_index + 3]  # Extract two-digit hexadecimal CP1252 byte code.
              try:
                _byte_val = int(_hex, 16)  # Parse hexadecimal byte value.
                _decoded = bytes([_byte_val]).decode("cp1252") if str is not bytes else chr(_byte_val).decode("cp1252")
                if _state.get("skip_chars", 0) > 0:
                  _state["skip_chars"] -= 1  # Consume hex escape as Unicode fallback skip.
                else:
                  _state["in_header"] = False  # Exit header phase on decoded character.
                  self._append_rtf_char(_decoded, _state)  # Emit decoded Windows-1252 character.
              except Exception:
                pass  # Ignore malformed two-digit hex escapes safely.
              _index += 3  # Advance past apostrophe and two hex digits.
            else:
              _index += 1  # Advance safely when truncated hex escape occurs at EOF.
          elif _next in ("\r", "\n"):
            _index += 1  # Treat backslash followed by newline as an implicit line break ignorable.
          elif _next == "~":
            _state["in_header"] = False  # Exit header phase on non-breaking space control symbol.
            self._append_rtf_char(u"\u00a0", _state)  # Emit Unicode non-breaking space (U+00A0).
            _index += 1  # Advance past tilde symbol.
          elif _next == "-":
            _index += 1  # Ignore optional soft-hyphen control symbol.
          elif _next == "_":
            _state["in_header"] = False  # Exit header phase on non-breaking hyphen control symbol.
            self._append_rtf_char(u"\u2011", _state)  # Emit Unicode non-breaking hyphen (U+2011).
            _index += 1  # Advance past underscore symbol.
          elif _next.isalpha():
            _word_start = _index  # Record start of ASCII control word name.
            while _index < _length and _rtf_text[_index].isalpha():
              _index += 1  # Scan contiguous ASCII letters forming the control word.
            _word = _rtf_text[_word_start:_index]  # Extract control word identifier.
            _param_start = _index  # Record start of optional signed integer parameter.
            if _index < _length and _rtf_text[_index] == "-":
              _index += 1  # Include leading minus sign on negative numeric parameter.
            while _index < _length and _rtf_text[_index].isdigit():
              _index += 1  # Scan contiguous ASCII digits forming the parameter.
            _param = _rtf_text[_param_start:_index] if _index > _param_start else None  # Extract parameter string.
            if _index < _length and _rtf_text[_index] == " ":
              _index += 1  # Consume single space delimiter terminating the RTF control word.
            self._apply_rtf_word(_word, _param, _state, _font_map, _color_map, _style_map, _ls_map)
          else:
            _index += 1  # Skip unrecognized non-alphabetic control symbol.
      elif _char in ("\r", "\n"):
        _index += 1  # Ignore raw line breaks in RTF source markup.
      else:
        if _state.get("skip_chars", 0) > 0:
          _state["skip_chars"] -= 1  # Skip ANSI fallback character following a \uN Unicode escape.
        elif not _state.get("in_header", False):
          self._append_rtf_char(_char, _state)  # Append literal body character to active paragraph.
        _index += 1  # Advance to next character in RTF input.

    _header_extra_parts = []  # Assemble preserved header control words and metadata groups.
    _header_extra = _state.get("header_extra", {})  # Retrieve header-level control words saved during parse.
    for _tag_name in sorted(_header_extra.keys()):
      _tag_param = _header_extra[_tag_name]  # Fetch optional numeric parameter for header tag.
      _header_extra_parts.append("\\" + _tag_name + (_tag_param if _tag_param is not None else ""))
    for _group_str in _header_groups:
      _header_extra_parts.append(_group_str)  # Append preserved header destination groups verbatim.
    self._model.extra_header_rtf = "".join(_header_extra_parts)  # Store serialized header metadata on model.
    if len(self._model.paragraphs) > 1 and self._model.paragraphs[-1]._length() == 0:
      self._model.paragraphs.pop()  # Drop trailing empty paragraph created by final \par.
    if len(self._model.paragraphs) == 0:
      self._model.paragraphs = [_paragraph()]  # Guarantee at least one paragraph exists in the model.
    self._model.modified = False  # Mark freshly loaded document as unmodified.
    _result = None  # Assign single-exit return value.
    return _result

  def _draw_tab_glyph(self, _cairo_context, _center_x, _base_y, _tab_align):
    # Draw a crisp Left, Center, Right, or Decimal tab-stop marker at (_center_x, _base_y).
    _cairo_context.save()
    _cairo_context.set_source_rgb(0.10, 0.10, 0.10)
    _cairo_context.set_line_width(1.6)
    _x = round(_center_x) + 0.5
    _y = round(_base_y) + 0.5
    if _tab_align == "left":
      _cairo_context.move_to(_x, _y - 6.0)
      _cairo_context.line_to(_x, _y)
      _cairo_context.line_to(_x + 5.0, _y)
      _cairo_context.stroke()
    elif _tab_align == "right":
      _cairo_context.move_to(_x, _y - 6.0)
      _cairo_context.line_to(_x, _y)
      _cairo_context.line_to(_x - 5.0, _y)
      _cairo_context.stroke()
    elif _tab_align == "center":
      _cairo_context.move_to(_x, _y - 6.0)
      _cairo_context.line_to(_x, _y)
      _cairo_context.move_to(_x - 4.5, _y)
      _cairo_context.line_to(_x + 4.5, _y)
      _cairo_context.stroke()
    elif _tab_align == "decimal":
      _cairo_context.move_to(_x, _y - 6.0)
      _cairo_context.line_to(_x, _y)
      _cairo_context.move_to(_x - 4.5, _y)
      _cairo_context.line_to(_x + 4.5, _y)
      _cairo_context.stroke()
      _cairo_context.arc(_x + 2.8, _y - 3.2, 1.1, 0.0, 6.2831853)
      _cairo_context.fill()
    _cairo_context.restore()
    _result = None
    return _result

  def _ensure_cursor_visible(self):
    # Adjust self._scrolled's vertical adjustment so the active caret stays visible inside the viewport.
    _vertical_adjust = self._scrolled.get_vadjustment()
    if _vertical_adjust is not None:
      _insert_iter = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _rect = self._textview.get_iter_location(_insert_iter)
      # Convert buffer y-coordinate to scrolled viewport coordinate (20px _page_box + live top margin).
      _top_margin_px = int(round(float(self._model.margin_top) * (96.0 / 1440.0)))
      _offset_y = 20 + _top_margin_px
      _caret_top = _rect.y + _offset_y
      _caret_bottom = _rect.y + _rect.height + _offset_y
      _view_top = _vertical_adjust.get_value()
      _view_height = _vertical_adjust.get_page_size()
      _pad = _rect.height * 2
      if _caret_top < (_view_top + _pad):
        _vertical_adjust.set_value(max(0.0, _caret_top - _pad))
      elif _caret_bottom > (_view_top + _view_height - _pad):
        _vertical_adjust.set_value(
          min(_vertical_adjust.get_upper() - _view_height, _caret_bottom - _view_height + _pad)
        )
    _result = False
    return _result

  def _escape_rtf_text(self, _text):
    # Escape backslashes, braces, tabs, and non-ASCII characters for RTF output.
    _parts = []
    for _char in _text:
      _code = ord(_char)
      if _char in (u"\\", u"{", u"}"):
        _parts.append(u"\\" + _char)  # Escape special RTF delimiter characters.
      elif _char == u"\t":
        _parts.append(u"\\tab ")  # Emit RTF tab control word.
      elif _code > 127:
        _signed = _code - 65536 if _code > 32767 else _code  # Convert to signed 16-bit RTF \uN value.
        _parts.append(u"\\u" + format(_signed, "d") + u"?")
      else:
        _parts.append(_char)
    _result = u"".join(_parts)
    return _result

  def _extract_rtf_group(self, _text, _open_brace_index):
    # Return the raw substring inside balanced braces starting at _open_brace_index.
    _depth = 0
    _index = _open_brace_index
    _length = len(_text)
    _end_index = _length
    _found = False

    while _index < _length and not _found:
      _char = _text[_index]
      if _char == "\\":
        # Skip escaped backslash or brace characters so they do not affect brace depth.
        _index += 2
      else:
        if _char == "{":
          _depth += 1
        elif _char == "}":
          _depth -= 1
          if _depth == 0:
            _end_index = _index
            _found = True
        _index += 1

    _result = _text[_open_brace_index + 1:_end_index]
    return _result

  def _resolve_paper_size(self, _base_width_pt, _base_height_pt):
    # Match portrait dimensions in points against GTK's standard paper sizes, or create a custom one.
    _matched_size = None
    _best_delta = 2.0
    for _candidate in Gtk.PaperSize.get_paper_sizes(False):
      _candidate_width = _candidate.get_width(Gtk.Unit.POINTS)
      _candidate_height = _candidate.get_height(Gtk.Unit.POINTS)
      _delta = max(abs(_base_width_pt - _candidate_width), abs(_base_height_pt - _candidate_height))
      if _delta < _best_delta:
        _best_delta = _delta
        _matched_size = _candidate
    if _matched_size is None:
      _matched_size = Gtk.PaperSize.new_custom(
        "py-pad-custom", "Document Page", _base_width_pt, _base_height_pt, Gtk.Unit.POINTS
      )
    _result = _matched_size
    return _result

  def _find_match(self, _query, _direction=1, _from_pos=None, _case_sensitive=False):
    # Find the next (direction=1) or previous (direction=-1) match from
    # the active selection edge (or _from_pos) without wrapping around
    # document boundaries.
    _result = None
    if _query:
      _needle = _query if _case_sensitive else _query.lower()
      _needle_len = len(_needle)
      _para_count = len(self._model.paragraphs)
      if _from_pos is None:
        _sel_start, _sel_end = self._get_model_selection()
        _anchor = _sel_end if _direction >= 0 else _sel_start
      else:
        _anchor = _from_pos

      # - Scan forward from the anchor to the bottom of the document.
      if _direction >= 0:
        _para_index = _anchor[0]
        while _para_index < _para_count and _result is None:
          _raw_text = self._model.paragraphs[_para_index]._plain_text()
          _haystack = _raw_text if _case_sensitive else _raw_text.lower()
          _search_from = _anchor[1] if _para_index == _anchor[0] else 0
          _hit = _haystack.find(_needle, _search_from)
          if _hit >= 0:
            _result = ((_para_index, _hit), (_para_index, _hit + _needle_len))
          _para_index += 1

      # - Scan backward from the anchor to the top of the document.
      else:
        _para_index = _anchor[0]
        while _para_index >= 0 and _result is None:
          _raw_text = self._model.paragraphs[_para_index]._plain_text()
          _haystack = _raw_text if _case_sensitive else _raw_text.lower()
          _search_end = _anchor[1] if _para_index == _anchor[0] else len(_haystack)
          _hit = _haystack.rfind(_needle, 0, _search_end)
          if _hit >= 0:
            _result = ((_para_index, _hit), (_para_index, _hit + _needle_len))
          _para_index -= 1
    return _result

  def _find_rtf_group_end(self, _text, _open_brace_index):
    # Return the index of the matching closing brace for the group at _open_brace_index.
    _body = self._extract_rtf_group(_text, _open_brace_index)  # Extract balanced brace group contents.
    _result = min(len(_text) - 1, _open_brace_index + len(_body) + 1)
    return _result

  def _find_step(self, _query, _direction=1, _parent=None, _case_sensitive=False):
    # Select and scroll to the next or previous match in the requested
    # direction.  When the search reaches the top or bottom without a
    # hit, prompt the user before wrapping to the opposite end.
    _found = False
    if _query:
      self._last_search = _query
      _match = self._find_match(_query, _direction, None, _case_sensitive)
      if _match is None:
        _owner = _parent if _parent is not None else self
        _edge_label = "beginning" if _direction >= 0 else "end"
        _prompt = Gtk.MessageDialog(
          transient_for=_owner,
          modal=True,
          message_type=Gtk.MessageType.QUESTION,
          buttons=Gtk.ButtonsType.NONE,
          text='"' + _query + '" not found'
        )
        _prompt.format_secondary_text("Search again from the " + _edge_label + "?")
        _cancel_button = _prompt.add_button("Cancel", Gtk.ResponseType.CANCEL)
        _find_button = _prompt.add_button("Find", Gtk.ResponseType.OK)
        _cancel_button.set_can_default(False)  # Don't select either button
        _find_button.set_can_default(False)
        _action_area = _prompt.get_action_area()
        _action_area.get_style_context().remove_class("linked")
        _action_area.set_spacing(12)
        _prompt.connect("show", lambda _dlg: _dlg.set_focus(None))
        _response = _prompt.run()
        _prompt.destroy()

        if _response == Gtk.ResponseType.OK:
          if _direction >= 0:
            _wrap_from = (0, 0)
          else:
            _last_index = len(self._model.paragraphs) - 1
            _wrap_from = (_last_index, self._model.paragraphs[_last_index]._length())
          _match = self._find_match(_query, _direction, _wrap_from, _case_sensitive)

      if _match is not None:
        _start_iter = self._model_pos_to_iter(*_match[0])
        _end_iter = self._model_pos_to_iter(*_match[1])
        self._buffer.select_range(_start_iter, _end_iter)
        self._textview.scroll_to_iter(_start_iter, 0.2, False, 0.0, 0.5)
        _found = True
    _result = _found
    return _result

  def _get_model_selection(self):
    # Return ((start_para, start_off), (end_para, end_off)) ordered from start to end.
    _bounds = self._buffer.get_selection_bounds()
    if len(_bounds) == 2:
      _start_iter, _end_iter = _bounds
      _start_pos = self._iter_to_model_pos(_start_iter)
      _end_pos = self._iter_to_model_pos(_end_iter)
      if _start_pos > _end_pos:
        _start_pos, _end_pos = _end_pos, _start_pos
      _result = (_start_pos, _end_pos)
    else:
      _insert_iter = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _pos = self._iter_to_model_pos(_insert_iter)
      _result = (_pos, _pos)
    return _result

  def _get_selected_marker_paragraphs(self):
    # Return (marker_para_indices, has_body_text_selected) for the active Gtk.TextBuffer selection.
    _marker_paras = []
    _has_text = False
    _bounds = self._buffer.get_selection_bounds()
    if len(_bounds) == 2:
      _start_iter, _end_iter = _bounds
      if _start_iter.compare(_end_iter) > 0:
        _start_iter, _end_iter = _end_iter, _start_iter
      _start_line = _start_iter.get_line()
      _end_line = _end_iter.get_line()
      _start_col = _start_iter.get_line_offset()
      _end_col = _end_iter.get_line_offset()
      _para_idx = max(0, _start_line)
      _last_idx = min(_end_line, len(self._para_line_map) - 1)
      while _para_idx <= _last_idx:
        _para = self._model.paragraphs[_para_idx]
        _marker_len = self._para_line_map[_para_idx][1]
        _para_len = _para._length()
        _line_from = _start_col if _para_idx == _start_line else 0
        _line_to = _end_col if _para_idx == _end_line else (_marker_len + _para_len)
        if _marker_len > 0 and _para.list_style != "none":
          _visible_marker_len = max(1, _marker_len - 1)
          if _line_from < _visible_marker_len and _line_to > _line_from:
            _marker_paras.append(_para_idx)
        if _line_to > _marker_len and _line_to > _line_from:
          _has_text = True
        _para_idx += 1
    _result = (_marker_paras, _has_text)
    return _result

  def _get_run_tags(self, _run):
    #  Return a list of pooled Gtk.TextTag objects matching a _text_run's formatting.
    _tags = []
    _tag_table = self._buffer.get_tag_table()  # Fetch buffer tag table for static named tags.
    if _run.bold:
      _tags.append(_tag_table.lookup("bold"))  # Apply bold weight tag.
    if _run.italic:
      _tags.append(_tag_table.lookup("italic"))  # Apply italic slant tag.
    if _run.underline:
      _tags.append(_tag_table.lookup("underline"))  # Apply single underline tag.
    if getattr(_run, "strike", False):
      _tags.append(_tag_table.lookup("strike"))  # Apply strikethrough tag when enabled on the run.

    # Look up or create a cached tag for this (font_family, point_size, script) tuple.
    _script_mode = getattr(_run, "script", "normal")  # Read baseline script mode (normal, sub, or super).
    _font_key = ("font", _run.font, round(_run.size, 2), _script_mode)
    _font_tag = self._tag_cache.get(_font_key)
    if _font_tag is None:
      if _script_mode == "super":
        _scaled_size = max(1.0, _run.size * 0.68)  # Scale superscript font size to 68% of base size.
        _rise_pango = int(round(0.42 * _run.size * Pango.SCALE))  # Raise baseline by 42% of font size.
        _font_tag = self._buffer.create_tag(
          None, family=_run.font, size_points=_scaled_size, rise=_rise_pango
        )  # Create superscript tag with raised baseline.
      elif _script_mode == "sub":
        _scaled_size = max(1.0, _run.size * 0.68)  # Scale subscript font size to 68% of base size.
        _rise_pango = int(round(-0.22 * _run.size * Pango.SCALE))  # Lower baseline by 22% of font size.
        _font_tag = self._buffer.create_tag(
          None, family=_run.font, size_points=_scaled_size, rise=_rise_pango
        )  # Create subscript tag with lowered baseline.
      else:
        _font_tag = self._buffer.create_tag(
          None, family=_run.font, size_points=_run.size, rise=0
        )  # Create normal baseline font tag.
      self._tag_cache[_font_key] = _font_tag  # Cache newly created font tag for reuse.
    _tags.append(_font_tag)

    # Look up or create a cached tag for foreground RGBA colour when explicitly set.
    if _run.rgba is not None:
      _color_key = ("rgba", _run.rgba)
      _color_tag = self._tag_cache.get(_color_key)
      if _color_tag is None:
        _gdk_rgba = Gdk.RGBA()  # Convert normalized RGBA tuple into Gdk.RGBA.
        _gdk_rgba.red = _run.rgba[0]
        _gdk_rgba.green = _run.rgba[1]
        _gdk_rgba.blue = _run.rgba[2]
        _gdk_rgba.alpha = _run.rgba[3]
        _color_tag = self._buffer.create_tag(None, foreground_rgba=_gdk_rgba)  # Create foreground colour tag.
        self._tag_cache[_color_key] = _color_tag  # Cache newly created colour tag for reuse.
      _tags.append(_color_tag)

    if getattr(_run, "hidden", False):
      _hidden_tag = _tag_table.lookup("hidden")  # Fetch static hidden visibility tag.
      _tag_count = _tag_table.get_size()
      if _hidden_tag is not None and _tag_count > 0:
        _hidden_tag.set_priority(_tag_count - 1)  # Keep hidden styling above dynamically created colour tags.
      _tags.append(_hidden_tag)

    _result = _tags
    return _result

  def _rebuild_style_combo(self):
    #  Repopulate self._style_combo from self._model.styles and select DEFAULT_STYLE when present.
    _was_updating = self._updating_toolbar  # Preserve outer toolbar guard state.
    self._updating_toolbar = True  # Suppress changed handler while rebuilding combo items.
    self._style_combo.remove_all()  # Clear existing style entries before repopulating.
    _default_index = -1  # Track index of DEFAULT_STYLE if present in self._model.styles.
    _index = 0
    while _index < len(self._model.styles):
      _style_name, _style_props = self._model.styles[_index]  # Unpack style name and properties.
      self._style_combo.append_text(_style_name)  # Append style display name to dropdown.
      if _style_name == DEFAULT_STYLE:
        _default_index = _index  # Record index of default Normal style.
      _index += 1
    if _default_index >= 0:
      self._style_combo.set_active(_default_index)  # Pre-select Normal when available.
    self._updating_toolbar = _was_updating  # Restore previous toolbar guard state.
    _result = None
    return _result

  def _replace_step(self, _query, _replacement, _replace_all=False, _parent=None, _case_sensitive=False):
    # Replace either the currently selected match (then advance to the
    # next match) or every match across the document in a single undo
    # step.  Returns the count of replacements made.
    _replaced_count = 0
    if _query:
      self._last_search = _query
      self._last_replace = _replacement
      _needle = _query if _case_sensitive else _query.lower()

      # Batch Replace All: push one undo snapshot before mutating any
      # paragraph so a single Ctrl+Z reverts the entire batch, and
      # advance past len(_replacement) so self-containing swaps such
      # as "cat" -> "caterpillar" never loop indefinitely.
      if _replace_all:
        _cursor_pos, _ = self._get_model_selection()
        _undo_pushed = False
        _para_index = 0
        while _para_index < len(self._model.paragraphs):
          _search_offset = 0
          _para_done = False
          while not _para_done:
            _raw_text = self._model.paragraphs[_para_index]._plain_text()
            _haystack = _raw_text if _case_sensitive else _raw_text.lower()
            _hit = _haystack.find(_needle, _search_offset)
            if _hit < 0:
              _para_done = True
            else:
              if not _undo_pushed:
                self._model._push_undo(_cursor_pos)
                _undo_pushed = True
              _hit_style = self._model._style_at(_para_index, _hit)
              self._model._delete_range(_para_index, _hit, _para_index, _hit + len(_query))
              if len(_replacement) > 0:
                self._model._insert_text(_para_index, _hit, _replacement, _hit_style)
              _search_offset = _hit + len(_replacement)
              _replaced_count += 1
          _para_index += 1
        if _replaced_count > 0:
          _last_index = max(0, len(self._model.paragraphs) - 1)
          _safe_off = min(_cursor_pos[1], self._model.paragraphs[_last_index]._length())
          _safe_pos = (min(_cursor_pos[0], _last_index), _safe_off)
          self._pending_style = None
          self._pending_style_is_named = False
          self._sync_view_from_model(_safe_pos, _safe_pos)

      # Single Replace: swap the active selection if it already
      # matches _query (preserving the first character's style and
      # skipping _insert_text when deleting with ""), then step to
      # the next occurrence.
      else:
        _sel_start, _sel_end = self._get_model_selection()
        _selected_matches = False
        if _sel_start != _sel_end and _sel_start[0] == _sel_end[0]:
          _para_text = self._model.paragraphs[_sel_start[0]]._plain_text()
          _selected_slice = _para_text[_sel_start[1]:_sel_end[1]]
          _compared_slice = _selected_slice if _case_sensitive else _selected_slice.lower()
          _selected_matches = (_compared_slice == _needle)

        if _selected_matches:
          self._model._push_undo(_sel_start)
          _first_style = self._model._style_at(*_sel_start)
          _after_pos = self._model._delete_range(*(_sel_start + _sel_end))
          if len(_replacement) > 0:
            _after_pos = self._model._insert_text(
              _after_pos[0], _after_pos[1], _replacement, _first_style
            )
          self._pending_style = None
          self._pending_style_is_named = False
          self._sync_view_from_model(_after_pos, _after_pos)
          _replaced_count = 1
        self._find_step(_query, 1, _parent, _case_sensitive)

    _result = _replaced_count
    return _result

  def _on_replace_dialog(self, _widget):
    # Open or focus a modeless Replace dialog with Close, Previous,
    # Next, Replace, and Replace All buttons.  Reuses the existing
    # window so repeated Ctrl+H presses do not stack dialogs.
    _existing = getattr(self, "_replace_dialog", None)
    if _existing is not None:
      _existing.present()
      _find_entry = getattr(self, "_replace_find_entry", None)
      if _find_entry is not None:
        _find_entry.grab_focus()
        _find_entry.select_region(0, -1)
    else:
      _dialog = Gtk.Dialog(title="Replace", transient_for=self, modal=False)
      _dialog.set_destroy_with_parent(True)
      _dialog.set_resizable(False)
      _close_button = _dialog.add_button("Close", Gtk.ResponseType.CLOSE)
      _close_button.set_can_default(False)

      # Force button images visible so themes that hide dialog icons
      # still render directional arrows on Previous and Next.  Leave
      # all action buttons without default focus on open.
      _prev_button = _dialog.add_button("Previous", 1)
      _prev_button.set_image(Gtk.Image.new_from_icon_name("go-previous", Gtk.IconSize.BUTTON))
      _prev_button.set_always_show_image(True)
      _prev_button.set_can_default(False)
      _next_button = _dialog.add_button("Next", 2)
      _next_button.set_image(Gtk.Image.new_from_icon_name("go-next", Gtk.IconSize.BUTTON))
      _next_button.set_image_position(Gtk.PositionType.RIGHT)
      _next_button.set_always_show_image(True)
      _next_button.set_can_default(False)
      _replace_button = _dialog.add_button("Replace", 3)
      _replace_button.set_can_default(False)
      _replace_all_button = _dialog.add_button("Replace All", 4)
      _replace_all_button.set_can_default(False)

      _content = _dialog.get_content_area()
      _content.set_spacing(6)
      _content.set_margin_top(10)
      _content.set_margin_bottom(10)
      _content.set_margin_start(10)
      _content.set_margin_end(10)

      _grid = Gtk.Grid()
      _grid.set_row_spacing(6)
      _grid.set_column_spacing(8)
      _find_label = Gtk.Label(label="Find:")
      _find_label.set_halign(Gtk.Align.END)
      _find_entry = Gtk.Entry()
      _find_entry.set_width_chars(28)
      _find_entry.set_text(self._last_search)

      _replace_label = Gtk.Label(label="Replace with:")
      _replace_label.set_halign(Gtk.Align.END)
      _replace_entry = Gtk.Entry()
      _replace_entry.set_width_chars(28)
      _replace_entry.set_text(getattr(self, "_last_replace", ""))

      _grid.attach(_find_label, 0, 0, 1, 1)
      _grid.attach(_find_entry, 1, 0, 1, 1)
      _grid.attach(_replace_label, 0, 1, 1, 1)
      _grid.attach(_replace_entry, 1, 1, 1, 1)
      _content.pack_start(_grid, False, False, 0)

      # Share _last_case_sensitive with the Find dialog so toggling
      # case matching stays consistent across both dialogs.
      _case_check = Gtk.CheckButton(label="Case sensitive")
      _case_check.set_active(getattr(self, "_last_case_sensitive", False))
      _content.pack_start(_case_check, False, False, 0)

      def _on_response(_dlg, _response_id):
        # Keep the dialog open while stepping or replacing; Close or
        # the window close button destroys it.
        _case_sensitive = _case_check.get_active()
        self._last_case_sensitive = _case_sensitive
        _query = _find_entry.get_text()
        _replacement = _replace_entry.get_text()
        if _response_id == 1:
          self._find_step(_query, -1, _dlg, _case_sensitive)
        elif _response_id == 2:
          self._find_step(_query, 1, _dlg, _case_sensitive)
        elif _response_id == 3:
          self._replace_step(_query, _replacement, False, _dlg, _case_sensitive)
        elif _response_id == 4:
          self._replace_step(_query, _replacement, True, _dlg, _case_sensitive)
        else:
          _dlg.destroy()

      def _on_destroy(_dlg):
        # Save the latest toggle state and clear cached references.
        self._last_case_sensitive = _case_check.get_active()
        self._last_replace = _replace_entry.get_text()
        self._replace_dialog = None
        self._replace_find_entry = None

      _dialog.connect("response", _on_response)
      _dialog.connect("destroy", _on_destroy)
      self._replace_dialog = _dialog
      self._replace_find_entry = _find_entry
      _dialog.show_all()
      _find_entry.grab_focus()
      _find_entry.select_region(0, -1)

  def _load_style_dialog_controls(self, _props, _font_widgets, _para_widgets, _tabs_widgets, _style_name=None):
    #  Populate Font, Paragraph, and List & Tabs dialog controls from a style property dictionary.
    _target_font = _props.get("font", self._model.default_font).lower()
    _font_combo = _font_widgets["font_combo"]
    _font_model = _font_combo.get_model()
    _font_idx = 0
    _font_found = False
    while _font_idx < len(_font_model) and not _font_found:
      if _font_model[_font_idx][0].lower() == _target_font:
        _font_combo.set_active(_font_idx)
        _font_found = True
      _font_idx += 1
    if not _font_found and len(_font_model) > 0:
      _font_combo.set_active(0)

    _font_widgets["size_spin"].set_value(float(_props.get("size", self._model.default_size)))
    _font_widgets["bold_check"].set_active(bool(_props.get("bold", False)))
    _font_widgets["italic_check"].set_active(bool(_props.get("italic", False)))
    _font_widgets["underline_check"].set_active(bool(_props.get("underline", False)))
    _font_widgets["strike_check"].set_active(bool(_props.get("strike", False)))  # Sync Strikethrough checkbox state.
    _font_widgets["color_btn"].set_style_rgba(_props.get("rgba", None))  # Sync swatch button with Automatic or RGBA.

    _para_widgets["left_spin"].set_value(round(float(_props.get("left_indent", 0)) / 1440.0, 2))
    _para_widgets["right_spin"].set_value(round(float(_props.get("right_indent", 0)) / 1440.0, 2))
    _para_widgets["first_spin"].set_value(round(float(_props.get("first_indent", 0)) / 1440.0, 2))
    _para_widgets["align_combo"].set_active_id(_props.get("align", "left"))
    _para_widgets["before_spin"].set_value(int(round(float(_props.get("space_before", 0)) / 20.0)))
    _para_widgets["after_spin"].set_value(int(round(float(_props.get("space_after", 0)) / 20.0)))
    _line_code = format(max(240, int(_props.get("line_spacing", 240))), "d")
    if _para_widgets["line_combo"].get_active_id() != _line_code:
      _para_widgets["line_combo"].set_active_id(_line_code)
      if _para_widgets["line_combo"].get_active_id() is None:
        _para_widgets["line_combo"].set_active(0)
    _para_widgets["keep_next_check"].set_active(bool(_props.get("keep_next", False)))
    _para_widgets["page_break_check"].set_active(bool(_props.get("page_break_before", False)))  # Sync Page break before.
    _next_style = _props.get("next_style", DEFAULT_STYLE)  # Read configured following style name.
    _is_pinned = (_style_name is not None and _next_style == _style_name)  # True when Enter stays in this style.
    _para_widgets["pin_style_check"].set_active(_is_pinned)  # Sync Pin style checkbox state.
    _para_widgets["pin_style_check"]._pin_toggled = False  # Track whether user explicitly toggled Pin style.

    _list_code = _props.get("list_style", "none")
    _list_combo = _tabs_widgets["list_combo"]
    _list_model = _list_combo.get_model()
    _l_idx = 0
    _l_found = False
    while _l_idx < len(_list_model) and not _l_found:
      if _list_model[_l_idx][0] == _list_code:
        _list_combo.set_active(_l_idx)
        _l_found = True
      _l_idx += 1
    if not _l_found:
      _list_combo.set_active(0)

    del _tabs_widgets["working_stops"][:]
    _tabs_widgets["working_stops"].extend(list(_props.get("tab_stops", [])))
    _tabs_widgets["rebuild_rows"]()
    _result = None
    return _result

  def _make_line_spacing_icon(self, _spacing_val):
    # Draw a toolbar Cairo pixbuf icon depicting Single (240), 1.5 (360), or Double (480) line spacing.
    _size = getattr(self, "_toolbar_pixel_size", 24)  # Match active GTK toolbar pixel size.
    _surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, _size, _size)
    _cr = cairo.Context(_surface)
    _cr.scale(_size / 24.0, _size / 24.0)  # Normalize drawing coordinates to a 24x24 canvas.
    _cr.set_source_rgb(0.15, 0.15, 0.15)
    _cr.set_line_width(1.6)
    if _spacing_val == 240:
      _y_rows = [5.0, 9.5, 14.0, 18.5]  # Draw four tightly spaced lines for Single (1.0) spacing.
    elif _spacing_val == 360:
      _y_rows = [5.5, 12.0, 18.5]  # Draw three medium-spaced lines for 1.5x line spacing.
    else:
      _y_rows = [5.0, 12.0, 19.0]  # Draw wider-gapped lines with vertical arrow cues for Double (2.0) spacing.
    for _y in _y_rows:
      _cr.move_to(8.0, _y)
      _cr.line_to(21.0, _y)  # Draw horizontal text-line bar on the right side of the icon.
      _cr.stroke()
    _cr.set_line_width(1.3)
    _cr.move_to(4.0, 5.0)
    _cr.line_to(4.0, 19.0)  # Draw vertical spacing indicator shaft on the left side.
    _cr.stroke()
    _cr.move_to(2.0, 7.5)
    _cr.line_to(4.0, 5.0)
    _cr.line_to(6.0, 7.5)  # Draw top arrowhead on vertical spacing indicator.
    _cr.stroke()
    _cr.move_to(2.0, 16.5)
    _cr.line_to(4.0, 19.0)
    _cr.line_to(6.0, 16.5)  # Draw bottom arrowhead on vertical spacing indicator.
    _cr.stroke()
    _result = Gdk.pixbuf_get_from_surface(_surface, 0, 0, _size, _size)
    return _result

  def _make_menu_item(self, _label, _icon_source=None, _accel=None):
    # Build a Gtk.ImageMenuItem from a theme icon name or GdkPixbuf, honoring gtk-menu-images.
    _menu_item = Gtk.ImageMenuItem.new_with_mnemonic(_label)
    if _icon_source is not None:
      if isinstance(_icon_source, GdkPixbuf.Pixbuf):
        _image = Gtk.Image.new_from_pixbuf(_icon_source)
      else:
        _image = Gtk.Image.new_from_icon_name(_icon_source, Gtk.IconSize.MENU)
      _menu_item.set_image(_image)
      # Let GTK3 show or hide the icon automatically based on desktop gtk-menu-images.
      _menu_item.set_always_show_image(False)

    # Register the keyboard shortcut on self._accel_group when an accelerator string is provided.
    if _accel is not None:
      _key, _mods = Gtk.accelerator_parse(_accel)
      _menu_item.add_accelerator("activate", self._accel_group, _key, _mods, Gtk.AccelFlags.VISIBLE)

    _result = _menu_item
    return _result

  def _on_color_button_clicked(self, _widget):
    # Open the shared Colour chooser dialog for the toolbar Colour button and apply to selection or pending style.
    _current_style = self._active_style()  # Inspect active character style at cursor, marker, or selection start.
    _confirmed, _rgba = self._choose_text_color(self, _current_style.rgba)  # Run shared colour chooser.
    if _confirmed:
      if _rgba is None:
        self._current_rgba.red, self._current_rgba.green, self._current_rgba.blue, self._current_rgba.alpha = (
          0.0, 0.0, 0.0, 1.0
        )  # Reset toolbar colour swatch to default black.
      else:
        self._current_rgba.red, self._current_rgba.green, self._current_rgba.blue, self._current_rgba.alpha = _rgba
      self._apply_selected_char_attrs(rgba=_rgba)
    _result = None
    return _result

  def _make_script_icon(self, _mode):
    # Draw a crisp Cairo pixbuf icon depicting 'x2' subscript or superscript for the toolbar.
    _size = getattr(self, "_toolbar_pixel_size", 24)
    _surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, _size, _size)
    _cr = cairo.Context(_surface)
    _cr.scale(_size / 24.0, _size / 24.0)
    _cr.set_source_rgb(0.15, 0.15, 0.15)
    _cr.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    _cr.set_font_size(14.0)
    _cr.move_to(4.0, 16.5)
    _cr.show_text("x")
    _cr.set_font_size(9.5)
    _sub_y = 20.5 if _mode == "sub" else 10.5
    _cr.move_to(13.0, _sub_y)
    _cr.show_text("2")
    _result = Gdk.pixbuf_get_from_surface(_surface, 0, 0, _size, _size)
    return _result

  def _make_list_icon(self, _style):
    # Draw a 24x24 Cairo pixbuf thumbnail representing the given list style for the combo box.
    _size = getattr(self, "_toolbar_pixel_size", 24)  # Default to large (24 px)  if not set.
    _surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, _size, _size)
    _cr = cairo.Context(_surface)
    _cr.scale(_size / 16.0, _size / 16.0)
    _cr.set_source_rgb(0.15, 0.15, 0.15)
    _cr.set_line_width(1.3)
    _labels = {
      "none": ["", ""],
      "bullet": ["*", "*"],
      "dec": ["1", "2"],
      "lcltr": ["a", "b"],
      "ucltr": ["A", "B"],
      "lcrm": ["i", "ii"],
      "ucrm": ["I", "II"]
    }.get(_style, ["", ""])
    _cr.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    _cr.set_font_size(6.8)
    for _row in range(2):
      _y = 6.2 + (_row * 6.4)
      if _style == "bullet":
        _cr.arc(2.5, _y - 2.0, 1.3, 0, 6.283)
        _cr.fill()
      elif _labels[_row]:
        _cr.move_to(0.5, _y)
        _cr.show_text(_labels[_row])
      _line_x = 1.0 if _style == "none" else 6.8
      _cr.move_to(_line_x, _y - 2.0)
      _cr.line_to(15.0, _y - 2.0)
      _cr.stroke()
    _result = Gdk.pixbuf_get_from_surface(_surface, 0, 0, _size, _size)
    return _result

  def _setup_tags(self):
    # Register reusable paragraph alignment, list indentation, and inline styling tags.
    _default_tab_px = int(round(720.0 * (96.0 / 1440.0)))  # Convert default 720-twip tab stop to 96-DPI pixels.
    _half_tab_px = int(round(360.0 * (96.0 / 1440.0)))  # Convert 360-twip list marker offset to 96-DPI pixels.
    _default_tabs = Pango.TabArray.new(16, True)  # Allocate default 16-stop tab array in pixel units.
    for _tab_index in range(16):
      _default_tabs.set_tab(_tab_index, Pango.TabAlign.LEFT, (_tab_index + 1) * _default_tab_px)  # Space default stops every 0.5 inch.
    self._textview.set_tabs(_default_tabs)  # Apply default tab stops to the editor text view.

    self._buffer.create_tag("align_left", justification=Gtk.Justification.LEFT)  # Left-aligned paragraph tag.
    self._buffer.create_tag("align_center", justification=Gtk.Justification.CENTER)  # Centered paragraph tag.
    self._buffer.create_tag("align_right", justification=Gtk.Justification.RIGHT)  # Right-aligned paragraph tag.
    self._buffer.create_tag("align_justify", justification=Gtk.Justification.FILL)  # Justified paragraph tag.
    _list_tabs = Pango.TabArray.new(16, True)  # Allocate tab array aligned to list text column.
    for _tab_index in range(16):
      _list_tabs.set_tab(_tab_index, Pango.TabAlign.LEFT, _tab_index * _default_tab_px)  # Align first tab stop with list body text.
    # self._buffer.create_tag("list_indent", left_margin=_default_tab_px, indent=-_half_tab_px, tabs=_list_tabs)  # Apply hanging indent for list items.
    self._buffer.create_tag("list_marker", editable=False)  # Protect rendered bullet/number markers from direct edits.
    self._buffer.create_tag("bold", weight=Pango.Weight.BOLD)  # Enable bold font weight.
    self._buffer.create_tag("italic", style=Pango.Style.ITALIC)  # Enable italic font slant.
    self._buffer.create_tag("underline", underline=Pango.Underline.SINGLE)  # Enable single underline decoration.
    self._buffer.create_tag("strike", strikethrough=True)  # Enable horizontal strikethrough line.
    self._buffer.create_tag("hidden", invisible=True, invisible_set=True)  # Hide text marked with RTF \v.
    return

  def _init_spellcheck(self):
    # Initialize GtkSpell checker on self._textview and wire formula/right-click safety guards.
    self._spell_checker = None  # Hold active GtkSpell.Checker instance or None when unavailable.
    self._spell_languages = []  # Cache sorted dictionary codes reported by GtkSpell.
    self._spell_lang_items = {}  # Map dictionary codes to their radio menu items.
    self._updating_spell_menu = False  # Guard against recursive radio menu toggle callbacks.
    self._buffer.connect_after("apply-tag", self._on_buffer_apply_tag)  # Strip false-positive tags on formulas.
    self._textview.connect("button-press-event", self._on_textview_button_press)  # Guard Aspell on right-click.

    if _GTKSPELL_AVAILABLE and GtkSpell is not None:
      try:
        _langs = list(GtkSpell.Checker.get_language_list())  # Query available Enchant/Aspell dictionary codes.
      except Exception:
        _langs = []  # Fall back to empty list if dictionary enumeration fails.
      self._spell_languages = sorted(_langs)  # Store dictionary codes in deterministic alphabetical order.

      if self._spell_languages:
        try:
          _checker = GtkSpell.Checker()  # Instantiate GtkSpell checker for the text view.
          _checker.set_language(None)  # Select default dictionary matching the active system locale.
          _checker.attach(self._textview)  # Bind live spellcheck underlines and context menu to text view.
          _checker.connect("language-changed", self._on_spell_checker_language_changed)  # Sync menu on change.
          self._spell_checker = _checker  # Retain active checker reference on window instance.
        except Exception:
          self._spell_checker = None  # Disable spellcheck cleanly if attachment or dictionary load fails.

    _has_spell = self._spell_checker is not None  # Track whether live spellchecking initialized successfully.
    if getattr(self, "_menu_spellcheck", None) is not None:
      self._updating_spell_menu = True  # Suppress toggle handler while syncing initial menu state.
      try:
        self._menu_spellcheck.set_active(_has_spell)  # Reflect active spellcheck state in Check Spelling item.
        self._menu_spellcheck.set_sensitive(_has_spell)  # Disable toggle when no dictionaries are available.
      finally:
        self._updating_spell_menu = False  # Re-enable menu toggle handler after state sync.
    if getattr(self, "_menu_spell_lang_item", None) is not None:
      self._menu_spell_lang_item.set_sensitive(_has_spell)  # Enable Language submenu only when checker is active.
    if _has_spell:
      self._sync_spell_language_menu()  # Select the active dictionary radio item in the Language submenu.
    _result = None
    return _result

  def _set_spellcheck_enabled(self, _enabled):
    # Attach or detach self._spell_checker on self._textview when toggled in the Edit menu.
    if not getattr(self, "_updating_spell_menu", False) and self._spell_checker is not None:
      if _enabled:
        try:
          self._spell_checker.attach(self._textview)
          self._spell_checker.recheck_all()
        except Exception:
          pass
      else:
        try:
          self._spell_checker.detach()
        except Exception:
          pass
      if getattr(self, "_menu_spell_lang_item", None) is not None:
        self._menu_spell_lang_item.set_sensitive(bool(_enabled))

  def _on_spell_language_selected(self, _widget, _lang_code):
    # Switch the active GtkSpell dictionary when a language radio item is chosen.
    if not getattr(self, "_updating_spell_menu", False) and _widget.get_active():
      if self._spell_checker is not None:
        try:
          self._spell_checker.set_language(_lang_code)
          if getattr(self, "_menu_spellcheck", None) is not None and not self._menu_spellcheck.get_active():
            self._menu_spellcheck.set_active(True)
          self._spell_checker.recheck_all()
        except Exception:
          pass

  def _on_spell_checker_language_changed(self, _checker, _new_lang):
    # Synchronize the Edit -> Spellcheck Language submenu when changed via the right-click menu.
    self._sync_spell_language_menu()

  def _on_style_combo_changed(self, _widget):
    # Apply the named paragraph style chosen in the formatting toolbar across selected paragraphs.
    if not self._updating_toolbar:
      _style_name = _widget.get_active_text()  # Read chosen style name from the toolbar dropdown.
      if _style_name:
        _start_pos, _end_pos = self._get_model_selection()  # Fetch current caret or selection bounds.
        _bound_pos = _end_pos if _start_pos != _end_pos else None  # Preserve selection only when non-empty.
        self._model._push_undo(_start_pos)  # Save an undo snapshot before applying named style.
        self._model._apply_named_style(_start_pos[0], _end_pos[0], _style_name)
        self._pending_style = None  # Clear any pending character override so the new style takes effect.
        self._pending_style_is_named = False
        self._sync_view_from_model(_start_pos, _bound_pos)  # Refresh view and restore caret/selection position.
        self._textview.grab_focus()  # Return keyboard focus to the document editor after choosing a style.
    _result = None
    return _result

  def _on_style_dialog(self, _widget):
    # Display the Style dialog to modify, create, or delete paragraph styles in self._model.styles.
    _start_pos, _end_pos = self._get_model_selection()  # Fetch active caret or selection bounds.
    _cur_para = self._model.paragraphs[_start_pos[0]]  # Inspect paragraph at the start of the selection.
    _cur_run = self._active_style()  # Capture active character formatting at cursor.
    _initial_style = _cur_para.style_name  # Keep None when unstyled so Normal is never modified accidentally.

    _para_snapshot = {
      "align": _cur_para.align,  # Capture active paragraph justification.
      "left_indent": _cur_para.left_indent,  # Capture active left indentation in twips.
      "first_indent": _cur_para.first_indent,  # Capture active first-line indentation in twips.
      "right_indent": getattr(_cur_para, "right_indent", 0),  # Capture active right indentation in twips.
      "space_before": getattr(_cur_para, "space_before", 0),  # Capture active space-before in twips.
      "space_after": getattr(_cur_para, "space_after", 0),  # Capture active space-after in twips.
      "line_spacing": getattr(_cur_para, "line_spacing", 240),  # Capture active line spacing multiplier.
      "keep_next": bool(getattr(_cur_para, "keep_next", False)),  # Capture active keep-with-next flag.
      "page_break_before": bool(getattr(_cur_para, "page_break_before", False)),  # Capture page-break-before flag.
      "list_style": _cur_para.list_style,  # Capture active bullet or numbering style.
      "tab_stops": list(_cur_para.tab_stops),  # Copy active custom tab stops list.
      "font": _cur_run.font,  # Capture active font family name from cursor run.
      "size": float(_cur_run.size),  # Capture active font size in points from cursor run.
      "bold": bool(_cur_run.bold),  # Capture active bold weight from cursor run.
      "italic": bool(_cur_run.italic),  # Capture active italic slant from cursor run.
      "underline": bool(_cur_run.underline),  # Capture active underline flag from cursor run.
      "strike": bool(_cur_run.strike),  # Capture active strikethrough flag from cursor run.
      "rgba": _cur_run.rgba  # Capture active RGBA colour tuple (or None for automatic black).
    }  # Snapshot active paragraph and run attributes as initial dialog defaults.

    _dialog = Gtk.Dialog(title="Style", transient_for=self, modal=True)  # Create modal Style dialog.
    _dialog.set_default_size(520, -1)  # Match dialog width across Font, Paragraph, and List dialogs.
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)  # Bind Enter key to confirm dialog changes.

    _cancel_button = _dialog.get_widget_for_response(Gtk.ResponseType.CANCEL)  # Retrieve generated Cancel button.
    _ok_button = _dialog.get_widget_for_response(Gtk.ResponseType.OK)  # Retrieve generated OK button.
    _action_area = _dialog.get_action_area()  # Fetch standard dialog action area container.
    _action_area.remove(_cancel_button)  # Detach Cancel from theme-padded action area.
    _action_area.remove(_ok_button)  # Detach OK from theme-padded action area.
    _action_area.set_no_show_all(True)  # Prevent empty action area from adding bottom padding.
    _action_area.hide()

    _button_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)  # Build custom right-aligned button row.
    _button_row.set_halign(Gtk.Align.END)  # Align right edge of OK flush with right-hand controls.
    _cancel_button.set_size_request(92, -1)  # Give Cancel and OK identical 92-pixel widths.
    _ok_button.set_size_request(92, -1)
    _button_row.pack_start(_cancel_button, False, False, 0)
    _button_row.pack_start(_ok_button, False, False, 0)

    _box = _dialog.get_content_area()
    _box.set_spacing(12)  # Match Paragraph and Tabs dialog spacing above bottom button row.
    _box.set_margin_top(10)
    _box.set_margin_bottom(12)
    _box.set_margin_start(14)
    _box.set_margin_end(14)

    # Top row A (Modify mode): Style selector dropdown + Delete button.
    _top_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _top_row.pack_start(Gtk.Label(label="Style:"), False, False, 0)
    _style_combo = Gtk.ComboBoxText()
    _top_row.pack_start(_style_combo, True, True, 0)
    _delete_btn = Gtk.Button(label="Delete")
    _top_row.pack_start(_delete_btn, False, False, 0)
    _box.pack_start(_top_row, False, False, 0)

    # Top row B (Create mode, shown in place of _top_row when "New Style..." is chosen): Name entry + Create button.
    _name_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _name_row.pack_start(Gtk.Label(label="Name:"), False, False, 0)
    _name_entry = Gtk.Entry()
    _name_entry.set_activates_default(True)
    _name_row.pack_start(_name_entry, True, True, 0)
    _create_btn = Gtk.Button(label="Create")
    _name_row.pack_start(_create_btn, False, False, 0)
    _box.pack_start(_name_row, False, False, 0)

    _notebook = Gtk.Notebook()
    _font_widgets = self._build_style_font_tab(_notebook)
    _para_widgets = self._build_style_para_tab(_notebook)
    _tabs_widgets = self._build_style_list_tabs_tab(_notebook)
    _box.pack_start(_notebook, False, False, 0)  # Prevent vertical expansion padding around the notebook.

    _working_styles = [(_n, dict(_p)) for (_n, _p) in self._model.styles]  # Copy styles for cancel-safe editing.
    _deleted_names = []  # Track style names queued for deletion until OK is clicked.
    _state = {"loading": False, "base_style": _initial_style}  # Track active parent style for New Style.

    def _on_pin_style_toggled(_btn):
      # Record when the user explicitly toggles the Pin style checkbox.
      if not _state["loading"]:
        _btn._pin_toggled = True  # Mark checkbox modified so _commit_style_dialog updates next_style.
      _done = None
      return _done

    _para_widgets["pin_style_check"].connect("toggled", _on_pin_style_toggled)

    def _rebuild_dialog_combo(_select_name):
      # Populate _style_combo from _working_styles plus trailing "New Style..." option (-1 when None).
      _state["loading"] = True
      _style_combo.remove_all()
      _target_idx = -1
      _idx = 0
      while _idx < len(_working_styles):
        _s_name = _working_styles[_idx][0]
        _style_combo.append_text(_s_name)
        if _select_name is not None and _s_name == _select_name:
          _target_idx = _idx
        _idx += 1
      _style_combo.append_text("New Style...")
      if _select_name == "New Style...":
        _target_idx = len(_working_styles)
      _style_combo.set_active(_target_idx)
      _state["loading"] = False
      _done = None
      return _done
    def _sync_mode_ui():
      # Swap between [Style: ... | Delete] and [Name: ... | Create] based on active dropdown selection.
      _sel_idx = _style_combo.get_active()
      _is_new = (_sel_idx == len(_working_styles))
      _has_target = (0 <= _sel_idx <= len(_working_styles))
      _top_row.set_visible(not _is_new)
      _name_row.set_visible(_is_new)
      _dialog.set_response_sensitive(Gtk.ResponseType.OK, _has_target or len(_deleted_names) > 0)
      if _is_new:
        _name_entry.grab_focus()
      elif 0 <= _sel_idx < len(_working_styles):
        _delete_btn.set_sensitive(_working_styles[_sel_idx][0] != DEFAULT_STYLE)
      else:
        _delete_btn.set_sensitive(False)
      _done = None
      return _done

    def _on_dialog_style_changed(_combo):
      # Load selected style properties into tabs (or base New Style... on the previously selected style).
      if not _state["loading"]:
        _sel_idx = _combo.get_active()
        if 0 <= _sel_idx < len(_working_styles):
          _chosen_name, _chosen_props = _working_styles[_sel_idx]
          _state["base_style"] = _chosen_name  # Remember active style in case New Style... is chosen next.
          _state["loading"] = True
          self._load_style_dialog_controls(
            _chosen_props, _font_widgets, _para_widgets, _tabs_widgets, _chosen_name
          )
          _state["loading"] = False
        elif _sel_idx == len(_working_styles):
          _state["loading"] = True
          _para_widgets["pin_style_check"].set_active(False)  # Default new styles to revert to Normal unless pinned.
          _para_widgets["pin_style_check"]._pin_toggled = False
          _state["loading"] = False
        _sync_mode_ui()
      _done = None
      return _done

    def _on_delete_clicked(_btn):
      # Remove selected non-Normal style from _working_styles (committed on OK).
      _sel_idx = _style_combo.get_active()
      if 0 <= _sel_idx < len(_working_styles):
        _rem_name = _working_styles[_sel_idx][0]
        if _rem_name != DEFAULT_STYLE:
          _deleted_names.append(_rem_name)
          del _working_styles[_sel_idx]
          _next_sel = _working_styles[min(_sel_idx, len(_working_styles) - 1)][0]
          _state["base_style"] = _next_sel
          _rebuild_dialog_combo(_next_sel)
          _state["loading"] = True
          self._load_style_dialog_controls(
            _working_styles[_style_combo.get_active()][1], _font_widgets, _para_widgets, _tabs_widgets, _next_sel
          )
          _state["loading"] = False
          _sync_mode_ui()
      _done = None
      return _done

    def _on_create_clicked(_btn):
      # Trigger OK confirmation directly when clicking Create in New Style mode.
      _dialog.response(Gtk.ResponseType.OK)
      _done = None
      return _done

    _style_combo.connect("changed", _on_dialog_style_changed)
    _delete_btn.connect("clicked", _on_delete_clicked)
    _create_btn.connect("clicked", _on_create_clicked)
    _rebuild_dialog_combo(_initial_style)
    _state["loading"] = True
    _init_sel_idx = _style_combo.get_active()
    if 0 <= _init_sel_idx < len(_working_styles):
      self._load_style_dialog_controls(
        _working_styles[_init_sel_idx][1], _font_widgets, _para_widgets, _tabs_widgets, _working_styles[_init_sel_idx][0]
      )  # Load the named style definition when the paragraph has a valid style_name.
    else:
      self._load_style_dialog_controls(_para_snapshot, _font_widgets, _para_widgets, _tabs_widgets, None)
    _state["loading"] = False

    _box.pack_start(_button_row, False, False, 0)  # Place custom button row below notebook tabs.
    _dialog.show_all()
    _ok_button.grab_default()  # Ensure OK remains the default Enter-key target after re-packing.
    _sync_mode_ui()
    _confirmed = False
    _done_loop = False
    while not _done_loop:
      _resp = _dialog.run()
      if _resp != Gtk.ResponseType.OK:
        _done_loop = True
      else:
        _sel_idx = _style_combo.get_active()
        _is_new = (_sel_idx == len(_working_styles))
        _new_name = _name_entry.get_text().strip() if _is_new else ""
        _duplicate = False
        if _is_new:
          for _existing_name, _existing_props in _working_styles:
            if _existing_name.lower() == _new_name.lower():
              _duplicate = True
        if _is_new and (not _new_name or _new_name == "New Style..." or _duplicate):
          _err = Gtk.MessageDialog(
            transient_for=_dialog,
            modal=True,
            message_type=Gtk.MessageType.WARNING,
            buttons=Gtk.ButtonsType.OK,
            text="Please enter a unique, non-empty style name."
          )
          _err.run()
          _err.destroy()
          _name_entry.grab_focus()
        else:
          _confirmed = True
          _done_loop = True

    if _confirmed:
      self._commit_style_dialog(
        _working_styles, _deleted_names, _style_combo.get_active(), _name_entry.get_text().strip(),
        _state["base_style"], _font_widgets, _para_widgets, _tabs_widgets, _start_pos, _end_pos
      )
    _dialog.destroy()
    _result = None
    return _result

  def _sync_spell_language_menu(self):
    # Select the radio menu item matching self._spell_checker.get_language().
    if self._spell_checker is not None and getattr(self, "_spell_lang_items", None):
      try:
        _active_lang = self._spell_checker.get_language() or ""
      except Exception:
        _active_lang = ""
      self._updating_spell_menu = True
      try:
        if _active_lang in self._spell_lang_items:
          self._spell_lang_items[_active_lang].set_active(True)
      finally:
        self._updating_spell_menu = False

  def _iter_to_model_pos(self, _text_iter):
    # Convert a Gtk.TextIter (including list marker regions) into (_para_index, _char_offset).
    _line = _text_iter.get_line()
    _line_offset = _text_iter.get_line_offset()
    if len(self._para_line_map) == 0:
      _result = (0, 0)
    else:
      _para_index = max(0, min(_line, len(self._para_line_map) - 1))
      _marker_len = self._para_line_map[_para_index][1]
      _para_len = self._model.paragraphs[_para_index]._length()
      # Clamp offsets inside the non-editable list marker prefix to content offset 0.
      _content_offset = max(0, min(_line_offset - _marker_len, _para_len))
      _result = (_para_index, _content_offset)
    return _result

  def _model_pos_to_iter(self, _para_index, _char_offset):
    # Convert a model (_para_index, _char_offset) into a valid Gtk.TextIter in the buffer.
    _safe_para = max(0, min(_para_index, len(self._model.paragraphs) - 1))
    _marker_len = self._para_line_map[_safe_para][1] if _safe_para < len(self._para_line_map) else 0
    _safe_offset = max(0, min(_char_offset, self._model.paragraphs[_safe_para]._length()))
    _res = self._buffer.get_iter_at_line_offset(_safe_para, _marker_len + _safe_offset)
    if isinstance(_res, tuple):
      _ok, _text_iter = _res
      if not _ok:
        _text_iter = self._buffer.get_end_iter()
    else:
      _text_iter = _res
    _result = _text_iter
    return _result

  def _sync_view_from_model(self, _cursor_pos=None, _selection_bound=None):
    #  Rebuild the Gtk.TextBuffer from self._model and restore cursor, scroll position, tags, and tab stops.
    _result = None  # Initialize single-exit return value.
    self._syncing_view = True  # Suppress buffer signal handlers during programmatic rebuild.
    _vertical_adjust = (
      self._scrolled.get_vadjustment() if getattr(self, "_scrolled", None) is not None else None
    )  # Fetch vertical scroll adjustment when realized.
    _saved_vscroll = _vertical_adjust.get_value() if _vertical_adjust is not None else 0.0  # Preserve scroll offset.
    self._apply_page_geometry()  # Synchronize sheet dimensions and margins with current model geometry.
    _buffer = self._buffer  # Target Gtk.TextBuffer for the active document view.
    _buffer.set_text("")  # Clear existing buffer text before inserting model paragraphs.
    self._para_line_map = []  # Reset mapping from model paragraph index to (line_start, marker_len).

    # Compute screen pixel conversion constants at 96 DPI.
    _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to screen pixels (96 DPI).
    _base_left_margin_px = int(round(float(self._model.margin_left) * _pixels_per_twip))  # Sheet left margin in px.
    _base_right_margin_px = int(round(float(self._model.margin_right) * _pixels_per_twip))  # Sheet right margin in px.
    _list_tab_px = int(round(720.0 * _pixels_per_twip))  # Default list text column offset (720 twips = 48 px).
    _hanging_px = int(round(360.0 * _pixels_per_twip))  # Hanging bullet/number offset (360 twips = 24 px).

    _justify_map = {
      "left": Gtk.Justification.LEFT,  # Map left alignment to Gtk.Justification.LEFT.
      "center": Gtk.Justification.CENTER,  # Map center alignment to Gtk.Justification.CENTER.
      "right": Gtk.Justification.RIGHT,  # Map right alignment to Gtk.Justification.RIGHT.
      "justify": Gtk.Justification.FILL  # Map justified alignment to Gtk.Justification.FILL.
    }

    # Iterate through all paragraphs in self._model and populate buffer runs and layout tags.
    for _para_index, _para in enumerate(self._model.paragraphs):
      _line_start = _buffer.get_end_iter().get_offset()  # Record buffer character offset where paragraph begins.
      _marker = self._model._format_list_marker(_para_index)  # Compute bullet/number prefix or empty string.
      _marker_len = len(_marker)  # Measure character length of non-editable list prefix.
      _marker_width_px = 0  # Track rendered pixel width of visible list bullet or numeral.
      self._para_line_map.append((_line_start, _marker_len))  # Save line metadata for cursor mapping.

      if _marker_len > 0:
        _iter = _buffer.get_end_iter()  # Position iterator at end of buffer.
        _buffer.insert(_iter, _marker)  # Insert bullet or sequence number followed by tab.
        _mark_start = _buffer.get_iter_at_offset(_line_start)  # Locate start of inserted marker.
        _mark_end = _buffer.get_iter_at_offset(_line_start + _marker_len)  # Locate end of inserted marker.
        _buffer.apply_tag_by_name("list_marker", _mark_start, _mark_end)  # Protect list marker from editing.
        _explicit_marker = getattr(_para, "list_marker_style", None)  # Fetch optional explicit marker formatting.
        if _explicit_marker is not None:
          _marker_style = _explicit_marker._clone(u"")  # Use explicit bullet/number style template when configured.
        elif len(_para.runs) > 0:
          _marker_style = _para.runs[0]._clone(u"")  # Inherit font family, size, and colour from first run.
        else:
          _marker_style = self._model._style_at(_para_index, 0)  # Fall back to active style on empty list lines.
        _marker_style.underline = False  # Keep bullet/number un-underlined.
        _marker_style.strike = False  # Keep bullet/number unstruck.
        _marker_style.hidden = False  # Keep bullet/number visible unless whole paragraph is hidden below.
        _marker_style.script = "normal"  # Keep bullet/number on normal baseline.
        for _tag in self._get_run_tags(_marker_style):
          _buffer.apply_tag(_tag, _mark_start, _mark_end)  # Apply styled tags to list marker.

        # Measure rendered pixel width of visible marker glyph (excluding trailing tab) for tab-stop alignment.
        _marker_label = _marker.rstrip(u"\t")  # Strip trailing tab character before measuring visible glyph width.
        if len(_marker_label) > 0:
          _measure_layout = self._textview.create_pango_layout(_marker_label)  # Create 96-DPI measurement layout.
          _font_desc = Pango.FontDescription()  # Build Pango font description matching _marker_style.
          _font_desc.set_family(_marker_style.font)  # Set marker font family name.
          _font_desc.set_size(int(round(_marker_style.size * Pango.SCALE)))  # Set marker point size in Pango units.
          _font_desc.set_weight(Pango.Weight.BOLD if _marker_style.bold else Pango.Weight.NORMAL)  # Set weight.
          _font_desc.set_style(Pango.Style.ITALIC if _marker_style.italic else Pango.Style.NORMAL)  # Set slant.
          _measure_layout.set_font_description(_font_desc)  # Apply font description to measurement layout.
          _, _marker_logical = _measure_layout.get_extents()  # Query logical advance rectangle of marker text.
          _marker_width_px = int(round(float(_marker_logical.width) / float(Pango.SCALE)))  # Convert width to pixels.

      _char_offset = _line_start + _marker_len  # Start offset for user-editable paragraph text.
      for _run in _para.runs:
        if len(_run.text) > 0:
          _iter = _buffer.get_end_iter()  # Position iterator at end of buffer.
          _buffer.insert(_iter, _run.text)  # Insert run's Unicode text segment.
          _run_start = _buffer.get_iter_at_offset(_char_offset)  # Locate start of inserted run.
          _run_end = _buffer.get_iter_at_offset(_char_offset + len(_run.text))  # Locate end of inserted run.
          for _tag in self._get_run_tags(_run):
            _buffer.apply_tag(_tag, _run_start, _run_end)  # Apply font, size, colour, and style tags.
          _char_offset += len(_run.text)  # Advance offset to end of inserted run.
      _line_end = _buffer.get_end_iter().get_offset()  # Record end offset of paragraph before newline.

      # Collapse paragraph newline and list marker when every run in the paragraph is marked hidden (\v).
      _all_runs_hidden = (
        len(_para.runs) > 0
        and all(getattr(_run, "hidden", False) for _run in _para.runs)
      )  # True when every text run in this paragraph is marked hidden.
      if _para_index < len(self._model.paragraphs) - 1:
        _newline_start_offset = _buffer.get_end_iter().get_offset()  # Locate newline offset before inserting break.
        _buffer.insert(_buffer.get_end_iter(), "\n")  # Separate paragraphs with a newline character.
        if _all_runs_hidden:
          _newline_start = _buffer.get_iter_at_offset(_newline_start_offset)
          _newline_end = _buffer.get_iter_at_offset(_newline_start_offset + 1)
          _buffer.apply_tag_by_name("hidden", _newline_start, _newline_end)  # Collapse newline on hidden line.
      if _all_runs_hidden and _marker_len > 0:
        _marker_hide_start = _buffer.get_iter_at_offset(_line_start)
        _marker_hide_end = _buffer.get_iter_at_offset(_line_start + _marker_len)
        _buffer.apply_tag_by_name("hidden", _marker_hide_start, _marker_hide_end)  # Hide marker on hidden line.
      # Apply paragraph-level alignment, indentation, vertical spacing, line spacing, and tab stops.
      _is_list = (_para.list_style != "none")  # Check whether paragraph renders as a bulleted or numbered list.
      _user_left_px = int(round(float(_para.left_indent) * _pixels_per_twip))  # Convert left indent to pixels.
      _user_first_px = int(round(float(_para.first_indent) * _pixels_per_twip))  # Convert first-line indent to pixels.
      _user_right_px = int(round(float(getattr(_para, "right_indent", 0)) * _pixels_per_twip))  # Convert right indent to pixels.
      _space_before_px = int(round(float(getattr(_para, "space_before", 0)) * _pixels_per_twip))  # Convert space before to pixels.
      _space_after_px = int(round(float(getattr(_para, "space_after", 0)) * _pixels_per_twip))  # Convert space after to pixels.
      _line_spacing_twips = max(240, int(getattr(_para, "line_spacing", 240)))  # Clamp line spacing to at least Single (240).
      if _is_list:
        _left_margin_px = max(0, _base_left_margin_px + _list_tab_px + _user_left_px)  # Offset list body by 0.5 in.
        _first_indent_px = -_hanging_px + _user_first_px  # Apply hanging indent for list marker column.
      else:
        _left_margin_px = max(0, _base_left_margin_px + _user_left_px)  # Apply standard left margin plus user indent.
        _first_indent_px = _user_first_px  # Apply signed first-line indentation offset.
      _right_margin_px = max(0, _base_right_margin_px + _user_right_px)  # Apply sheet right margin plus user indent.

      _para_tag = _buffer.create_tag(
        None,
        justification=_justify_map.get(_para.align, Gtk.Justification.LEFT),
        left_margin=_left_margin_px,
        right_margin=_right_margin_px,
        indent=_first_indent_px,
        pixels_above_lines=_space_before_px,
        pixels_below_lines=_space_after_px,
        tabs=self._build_tabs(_para, _is_list, 96.0, _marker_width_px)
      )  # Create anonymous paragraph layout tag with geometry, spacing, and marker-aware tab stops.
      if _line_spacing_twips > 240:
        _ref_pt = float(self._model.default_size)  # Track tallest font size in paragraph for line leading math.
        for _run in _para.runs:
          if _run.size > _ref_pt:
            _ref_pt = float(_run.size)  # Update reference point size from tallest run.
        _extra_leading_px = int(
          round(((_line_spacing_twips - 240.0) / 240.0) * _ref_pt * (96.0 / 72.0))
        )  # Compute extra inter-line pixels.
        _para_tag.set_property("pixels-inside-wrap", max(0, _extra_leading_px))  # Add inter-line spacing in pixels.
      _para_start_iter = _buffer.get_iter_at_offset(_line_start)  # Locate start of paragraph span in buffer.
      _tag_end = _line_end + 1 if _para_index < len(self._model.paragraphs) - 1 else _line_end  # Include newline.
      _para_end_iter = _buffer.get_iter_at_offset(_tag_end)  # Resolve end iterator so empty lines keep margins.
      _buffer.apply_tag(_para_tag, _para_start_iter, _para_end_iter)  # Apply paragraph layout tag to buffer span.
      if len(_para.runs) == 0 and _para_start_iter.get_offset() < _para_end_iter.get_offset():
        _empty_style = self._model._style_at(_para_index, 0)  # Resolve font and size for empty paragraph.
        for _tag in self._get_run_tags(_empty_style):
          _buffer.apply_tag(_tag, _para_start_iter, _para_end_iter)  # Size empty line caret height to match style.

    # Update TextView default margins and justification from the final paragraph so empty trailing lines align.
    if len(self._model.paragraphs) > 0:
      _last_para = self._model.paragraphs[-1]  # Inspect trailing paragraph in document model.
      _last_is_list = (_last_para.list_style != "none")  # True when trailing paragraph is a list item.
      _last_left_px = max(
        0,
        _base_left_margin_px
        + (_list_tab_px if _last_is_list else 0)
        + int(round(float(_last_para.left_indent) * _pixels_per_twip))
      )  # Compute trailing paragraph left margin in pixels.
      _last_right_px = max(
        0,
        _base_right_margin_px + int(round(float(getattr(_last_para, "right_indent", 0)) * _pixels_per_twip))
      )  # Compute trailing paragraph right margin in pixels.
      _last_first_px = (
        (-_hanging_px if _last_is_list else 0)
        + int(round(float(_last_para.first_indent) * _pixels_per_twip))
      )  # Compute trailing paragraph first-line indent in pixels.
      self._textview.set_left_margin(_last_left_px)  # Ensure empty trailing line places caret at exact left indent.
      self._textview.set_right_margin(_last_right_px)  # Ensure empty trailing line honours right indent.
      self._textview.set_indent(_last_first_px)  # Ensure empty trailing line honours first-line indent.
      self._textview.set_justification(
        _justify_map.get(_last_para.align, Gtk.Justification.LEFT)
      )  # Ensure empty trailing line places caret at center, right, or justified position immediately.

    # Restore caret position or active text selection in the rebuilt buffer.
    if _cursor_pos is not None:
      _insert_iter = self._model_pos_to_iter(_cursor_pos[0], _cursor_pos[1])  # Map target cursor pos to TextIter.
      if _selection_bound is not None:
        _bound_iter = self._model_pos_to_iter(_selection_bound[0], _selection_bound[1])  # Map selection bound.
        _buffer.select_range(_insert_iter, _bound_iter)  # Restore active text selection range.
      else:
        _buffer.place_cursor(_insert_iter)  # Place collapsed caret at target model position.

    self._syncing_view = False  # Re-enable buffer signal handlers after rebuild completes.
    self._sync_toolbar_to_cursor()  # Refresh toolbar toggle buttons, font controls, and title bar.
    self._update_title()  # Refresh window title bar filename and unsaved asterisk.
    if getattr(self, "_ruler_bar", None) is not None:
      self._ruler_bar.queue_draw()  # Redraw ruler markers to reflect active paragraph tab stops and indents.

    def _restore_scroll_and_cursor():
      #  Restore prior scroll offset first, then nudge only if the caret scrolled out of view.
      _done = False  # Return False so GLib runs this idle callback once.
      if _vertical_adjust is not None:
        _max_scroll = max(0.0, _vertical_adjust.get_upper() - _vertical_adjust.get_page_size())  # Clamp scroll bound.
        _vertical_adjust.set_value(max(0.0, min(_max_scroll, _saved_vscroll)))  # Restore pre-rebuild scroll position.
      self._ensure_cursor_visible()  # Scroll minimally only if the active caret moved outside the viewport.
      return _done

    GLib.idle_add(_restore_scroll_and_cursor)  # Defer scroll restoration until layout settles.
    return _result

  def _sync_toolbar_to_cursor(self):
    # Update toolbar widgets and empty-line caret font to reflect the active style at the cursor.
    self._updating_toolbar = True
    _style = self._active_style()
    if getattr(self, "_caret_css_provider", None) is None:
      self._caret_css_provider = Gtk.CssProvider()
      self._textview.get_style_context().add_provider(
        self._caret_css_provider,
        Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION + 1
      )
    _safe_family = _style.font.replace('"', '\\"')
    _caret_css = (
      '.document-page { font-family: "' + _safe_family + '"; font-size: ' + format(_style.size, "g") + 'pt; }'
    ).encode("utf-8")
    try:
      self._caret_css_provider.load_from_data(_caret_css)
    except Exception:
      pass

    _font_model = self._font_combo.get_model()
    _font_matched = False
    _font_index = 0
    _target_font_lower = _style.font.lower()
    while _font_index < len(_font_model) and not _font_matched:
      if _font_model[_font_index][0].lower() == _target_font_lower:
        self._font_combo.set_active(_font_index)
        _font_matched = True
      _font_index += 1
    if not _font_matched:
      self._font_combo.set_active(-1)

    _target_size_text = format(int(round(_style.size)), "d")
    _size_model = self._size_combo.get_model()
    _size_matched = False
    _size_index = 0
    while _size_index < len(_size_model) and not _size_matched:
      if _size_model[_size_index][0] == _target_size_text:
        self._size_combo.set_active(_size_index)
        _size_matched = True
      _size_index += 1
    if not _size_matched:
      self._size_combo.set_active(-1)

    self._button_bold.set_active(_style.bold)
    self._button_italic.set_active(_style.italic)
    self._button_underline.set_active(_style.underline)
    if _style.rgba is not None:
      self._current_rgba.red = _style.rgba[0]
      self._current_rgba.green = _style.rgba[1]
      self._current_rgba.blue = _style.rgba[2]
      self._current_rgba.alpha = _style.rgba[3]
    else:
      self._current_rgba.red, self._current_rgba.green, self._current_rgba.blue, self._current_rgba.alpha = (0.0, 0.0, 0.0, 1.0)

    _start_pos, _ = self._get_model_selection()
    _para = self._model.paragraphs[_start_pos[0]]

    # Sync named paragraph style combo box (blank when style_name is None or manually customized).
    _style_matched = False
    _active_style_name = getattr(_para, "style_name", None)
    if _active_style_name and (self._pending_style is None or getattr(self, "_pending_style_is_named", False)):
      _style_index = 0
      while _style_index < len(self._model.styles) and not _style_matched:
        if self._model.styles[_style_index][0] == _active_style_name:
          self._style_combo.set_active(_style_index)  # Select active paragraph style in dropdown.
          _style_matched = True
        _style_index += 1
    if not _style_matched:
      self._style_combo.set_active(-1)  # Leave style dropdown blank for unstyled/customized text.

    _list_model = self._list_combo.get_model()
    _list_matched = False
    _list_index = 0
    while _list_index < len(_list_model) and not _list_matched:
      if _list_model[_list_index][0] == _para.list_style:
        self._list_combo.set_active(_list_index)
        _list_matched = True
      _list_index += 1
    if not _list_matched:
      self._list_combo.set_active(0)

    if _para.align in self._align_buttons:
      self._align_buttons[_para.align].set_active(True)
    _line_sp = max(240, int(getattr(_para, "line_spacing", 240)))
    if _line_sp in self._spacing_buttons:
      self._spacing_buttons[_line_sp].set_active(True)

    self._button_undo.set_sensitive(self._model._can_undo())
    self._button_redo.set_sensitive(self._model._can_redo())
    self._menu_undo.set_sensitive(self._model._can_undo())
    self._menu_redo.set_sensitive(self._model._can_redo())
    self._updating_toolbar = False
    _result = None
    return _result

  def _toggle_list(self, _list_style):
    # Toggle a list style on or off across the currently selected paragraphs.
    _start_pos, _end_pos = self._get_model_selection()
    self._model._push_undo(_start_pos)
    _cur = self._model.paragraphs[_start_pos[0]].list_style
    _next = "none" if _cur == _list_style else _list_style
    self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_next, _list_start=1)
    self._sync_view_from_model(_start_pos, _end_pos)

  def _toggle_char_attr(self, _attr, _value):
    # Apply bold/italic/underline to selected markers/text or store it for upcoming typing.
    if not self._updating_toolbar:
      self._apply_selected_char_attrs(**{_attr: _value})
    return

  def _toggle_script(self, _mode, _active):
    # Toggle subscript or superscript mutually exclusively on the selection or pending style.
    if not self._updating_toolbar:
      _new_script = _mode if _active else "normal"  # Choose target script mode or revert to normal.
      _start_pos, _end_pos = self._get_model_selection()  # Fetch current caret or selection bounds.
      if _start_pos != _end_pos:
        self._model._push_undo(_start_pos)  # Save an undo snapshot before modifying script style.
        self._model._apply_run_style(*(_start_pos + _end_pos), script=_new_script)  # Apply script style to selection.
        self._sync_view_from_model(_start_pos, _end_pos)  # Refresh the view while preserving selection.
      else:
        _style = self._active_style()  # Clone active style for upcoming typed characters.
        _style.script = _new_script
        self._pending_style = _style  # Store updated script mode for next keystrokes.
        self._pending_style_is_named = False
    return

  def _schedule_view_sync(self, _cursor_pos, _sel_bound_pos=None):
    # Defer buffer rebuild until after GTK finishes unwinding active TextBuffer signals.
    def _do_sync():
      self._sync_view_from_model(_cursor_pos, _sel_bound_pos if _sel_bound_pos is not None else _cursor_pos)
      _done = False
      return _done
    GLib.idle_add(_do_sync, priority=GLib.PRIORITY_HIGH_IDLE)

  def _next_indent_stop(self, _para, _direction):
    # Compute the next (+1) or previous (-1) indent stop in twips (0.50 in for lists, 0.25 in otherwise).
    _is_list = (_para.list_style != "none")  # True for both bulleted and numbered list paragraphs.
    _min_left = -720 if _is_list else 0  # Allow both list types down to -0.50 in (-720 twips).
    _max_left = 7200  # Cap maximum left indentation at 5.0 inches (7200 twips).
    _current_left = _para.left_indent  # Read current paragraph left indent in twips.
    _step_twips = 720 if _is_list else 360  # Step 0.50 in (720 twips) for lists, 0.25 in (360 twips) otherwise.

    # Build sorted candidate stops from custom tab_stops (if any) plus the default grid.
    _candidates = set([_min_left, -360, 0]) if _is_list else set([0])  # Include -0.25 in marker-flush stop on lists.
    _grid_stop = 0
    while _grid_stop <= _max_left:
      if _grid_stop >= _min_left:
        _candidates.add(_grid_stop)
      _grid_stop += _step_twips

    _raw_stops = getattr(_para, "tab_stops", None) or []
    for _stop_entry in _raw_stops:
      _stop_pos = _stop_entry[0] if isinstance(_stop_entry, (tuple, list)) else int(_stop_entry)
      if _min_left <= _stop_pos <= _max_left:
        _candidates.add(_stop_pos)

    _sorted_stops = sorted(_candidates)
    _target_left = _current_left
    if _direction > 0:
      for _stop_pos in _sorted_stops:
        if _stop_pos > _current_left and _target_left == _current_left:
          _target_left = _stop_pos  # Pick the nearest stop strictly to the right of _current_left.
    elif _direction < 0:
      for _stop_pos in reversed(_sorted_stops):
        if _stop_pos < _current_left and _target_left == _current_left:
          _target_left = _stop_pos  # Pick the nearest stop strictly to the left of _current_left.

    _result = max(_min_left, min(_max_left, _target_left))
    return _result

  def _skip_group(self, _stripped_group):
    # Return True when an RTF group is a non-text destination that should be skipped.
    _prefixes = (
      "\\pict", "\\shppict", "\\nonshppict", "\\fldinst",
      "\\object", "\\objdata", "\\datastore", "\\themedata",
      "\\header", "\\footer"
    )  # Destination control words whose group bodies contain binary or non-body metadata.
    _matched = False  # Track whether _stripped_group starts with a known skip prefix.
    _index = 0  # Scan index across _prefixes.
    _count = len(_prefixes)  # Total number of destination prefixes to test.
    while _index < _count and not _matched:
      _prefix = _prefixes[_index]  # Fetch candidate RTF destination control word.
      if _stripped_group.startswith(_prefix):
        _next_pos = len(_prefix)  # Character offset immediately following the candidate prefix.
        if _next_pos >= len(_stripped_group) or not _stripped_group[_next_pos].isalpha():
          _matched = True  # Confirm whole control-word boundary before skipping group.
      _index += 1  # Advance to the next candidate prefix.
    _result = _matched  # Assign match result to single-exit return variable.
    return _result

  def _step_paragraph_indent(self, _delta_twips):
    # Snap left indentation to the next or previous indent stop while keeping named paragraph styles intact.
    _start_pos, _end_pos = self._get_model_selection()  # Fetch active selection start and end bounds.
    _first_para = min(_start_pos[0], _end_pos[0])  # Resolve first paragraph index in selection.
    _last_para = max(_start_pos[0], _end_pos[0])  # Resolve last paragraph index in selection.
    _direction = 1 if int(_delta_twips) > 0 else -1  # Determine step direction (+1 indent, -1 outdent).
    _changed = False  # Track whether any paragraph indentation actually moved.
    _para_index = _first_para
    while _para_index <= _last_para:
      _para = self._model.paragraphs[_para_index]  # Target paragraph in the document model.
      _target_left = self._next_indent_stop(_para, _direction)  # Compute next valid indent stop in twips.
      if _target_left != _para.left_indent:
        if not _changed:
          self._model._push_undo(_start_pos)  # Snapshot document before modifying indentation.
          _changed = True
        _para.left_indent = _target_left  # Update left indentation without clearing style_name.
      _para_index += 1
    if _changed:
      self._model.modified = True  # Flag document as modified after indentation change.
      self._sync_view_from_model(_start_pos, _end_pos)  # Re-render text view and ruler markers.
    _result = _changed
    return _result

  def _on_about_dialog(self, _widget):
    # Display the About dialog with program version and license details.
    _dialog = Gtk.AboutDialog(transient_for=self, modal=True)
    _dialog.set_program_name(NAME)
    _dialog.set_version(VERSION)
    _dialog.set_comments("Preserving the memory of WordPad.")
    _dialog.set_license_type(Gtk.License.GPL_3_0)
    _dialog.run()
    _dialog.destroy()
  def _on_buffer_apply_tag(self, _buffer, _tag, _start_iter, _end_iter):
    # Strip gtkspell-misspelled only from tokens with digits or mixed normal/sub/superscript runs.
    if _tag.get_property("name") == "gtkspell-misspelled":
      _word_text = _buffer.get_text(_start_iter, _end_iter, False)  # Extract spanned token text for inspection.
      if not isinstance(_word_text, _unicode):
        _word_text = _word_text.decode("utf-8", errors="replace")  # Decode UTF-8 bytes to Unicode in Python 2.
      _has_digit = any(_char.isdigit() for _char in _word_text)  # Detect formulas or codes with digits (e.g., H2O).
      _scripts = set()  # Collect distinct script modes ("normal", "sub", "super") across the token.
      _start_pos = self._iter_to_model_pos(_start_iter)  # Map buffer start iterator to (para, offset).
      _end_pos = self._iter_to_model_pos(_end_iter)  # Map buffer end iterator to (para, offset).
      if _start_pos[0] == _end_pos[0] and 0 <= _start_pos[0] < len(self._model.paragraphs):
        _para = self._model.paragraphs[_start_pos[0]]  # Fetch paragraph containing the tagged word.
        _cursor = 0  # Track cumulative character offset across runs in the paragraph.
        for _run in _para.runs:
          _run_end = _cursor + len(_run.text)  # Compute end character offset for the current run.
          if _run_end > _start_pos[1] and _cursor < _end_pos[1]:
            _scripts.add(getattr(_run, "script", "normal"))  # Record script mode of each overlapping run.
          _cursor = _run_end  # Advance offset to the start of the next run.
      if _has_digit or len(_scripts) > 1:
        _start_mark = _buffer.create_mark(None, _start_iter, True)  # Anchor span start across idle callback.
        _end_mark = _buffer.create_mark(None, _end_iter, False)  # Anchor span end across idle callback.

        def _clear_misspelled_tag():
          # Remove the deferred misspelled tag using saved marks and clean up the marks.
          if not _start_mark.get_deleted() and not _end_mark.get_deleted():
            _from_iter = _buffer.get_iter_at_mark(_start_mark)  # Resolve live iterator from start mark.
            _to_iter = _buffer.get_iter_at_mark(_end_mark)  # Resolve live iterator from end mark.
            _buffer.remove_tag(_tag, _from_iter, _to_iter)  # Clear false-positive red underline from token.
          if not _start_mark.get_deleted():
            _buffer.delete_mark(_start_mark)  # Release temporary start mark from the buffer.
          if not _end_mark.get_deleted():
            _buffer.delete_mark(_end_mark)  # Release temporary end mark from the buffer.
          _done = False  # Return False so GLib runs this cleanup callback only once.
          return _done

        GLib.idle_add(_clear_misspelled_tag, priority=GLib.PRIORITY_HIGH_IDLE)  # Defer removal until tag pass ends.
    _result = None
    return _result

  def _on_buffer_begin_user_action(self, _buffer):
    # Track nested GTK user actions so multi-step edits (like spellcheck or over-typing) share one undo step.
    if not self._syncing_view:
      _depth = getattr(self, "_user_action_depth", 0)
      if _depth == 0:
        self._user_action_id = getattr(self, "_user_action_id", 0) + 1
        self._user_action_ops = 0
        self._user_action_tail_key = None
        self._user_action_insert_pos = None  # Reset post-delete insert target at start of user action.
      self._user_action_depth = _depth + 1
    return

  def _on_buffer_end_user_action(self, _buffer):
    # Close an active GTK user action, hand off its trailing coalescing key, and re-run spellcheck if needed.
    if not self._syncing_view:
      _depth = getattr(self, "_user_action_depth", 0)  # Read active nested user-action depth.
      if _depth > 0:
        self._user_action_depth = _depth - 1  # Decrement active user-action nesting counter.
      if getattr(self, "_user_action_depth", 0) == 0:
        _ops = getattr(self, "_user_action_ops", 0)
        if _ops > 1:
          self._model._last_undo_key = getattr(self, "_user_action_tail_key", None)  # Keep trailing word-coalesce key.
          if getattr(self, "_spell_checker", None) is not None and getattr(self._menu_spellcheck, "get_active", lambda: False)():
            def _recheck_after_sync():
              # Re-scan the rebuilt buffer once deferred view sync completes so remaining underlines persist.
              if getattr(self, "_spell_checker", None) is not None and self._menu_spellcheck.get_active():
                try:
                  self._spell_checker.recheck_all()
                except Exception:
                  pass
              _done = False  # Return False so GLib runs this callback only once.
              return _done

            GLib.idle_add(_recheck_after_sync, priority=GLib.PRIORITY_DEFAULT_IDLE)
        self._user_action_insert_pos = None  # Clear any unconsumed post-delete target when user action ends.
        self._pending_style = None  # Clear any transient style captured during a user-action replacement.
        self._pending_style_is_named = False
    return

  def _on_buffer_insert_text(self, _buffer, _location, _text, _len):
    #  Intercept user text insertion, coalesce word typing or user actions, and schedule view re-render.
    if not self._syncing_view:
      _buffer.stop_emission_by_name("insert-text")  # Prevent Gtk.TextBuffer from mutating directly.
      if not isinstance(_text, _unicode):
        _text = _text.decode("utf-8", errors="replace")  # Decode UTF-8 bytes to Unicode in Python 2.
      _saved_pos = getattr(self, "_user_action_insert_pos", None)  # Check post-delete position inside compound action.
      self._user_action_insert_pos = None  # Consume immediately so stale positions never leak.
      if _saved_pos is not None and getattr(self, "_user_action_depth", 0) > 0:
        _insert_para, _insert_offset = _saved_pos  # Use exact post-delete coordinates from _on_buffer_delete_range.
      elif self._buffer.get_has_selection():
        # _on_buffer_delete_range already deleted the selection in self._model; insert at its start.
        _insert_para, _insert_offset = self._get_model_selection()[0]
      else:
        _insert_para, _insert_offset = self._iter_to_model_pos(_location)  # Map buffer iterator to model coordinates.
      if len(_text) == 1 and not _text.isspace():
        _natural_key = ("insert_word", _insert_para)  # Coalesce contiguous non-space typing in one paragraph.
      else:
        _natural_key = None  # Break undo coalescing on whitespace or multi-character insertions.
      if getattr(self, "_user_action_depth", 0) > 0:
        self._user_action_ops = getattr(self, "_user_action_ops", 0) + 1  # Count operations inside user action.
        self._user_action_tail_key = _natural_key  # Record trailing word key for subsequent typing.
      if getattr(self, "_user_action_depth", 0) > 0 and getattr(self, "_user_action_ops", 0) > 1:
        _coalesce_key = ("user_action", getattr(self, "_user_action_id", 0))  # Group compound user actions.
      else:
        _coalesce_key = _natural_key  # Use single-operation word-coalescing key.
      self._model._push_undo((_insert_para, _insert_offset), _coalesce_key)  # Save undo snapshot before mutating.
      _prev_style_name = self._model.paragraphs[_insert_para].style_name  # Record style name prior to insertion.
      _base_style = self._model._style_at(_insert_para, _insert_offset)  # Resolve active run style at caret.
      _style = (
        self._pending_style
        if self._pending_style is not None
        else _base_style
      )  # Choose pending character override or active run style at insertion point.
      if (self._pending_style is not None) and len(_text.strip(u"\n")) > 0:
        if self._pending_style.font != _base_style.font or abs(self._pending_style.size - _base_style.size) > 1e-6:
          self._model.paragraphs[_insert_para].style_name = None  # Clear named style only on font or size override.
      _new_pos = self._model._insert_text(_insert_para, _insert_offset, _text, _style)  # Insert text into model.
      # Preserve manual pending overrides across blank lines only when staying in the same paragraph style.
      if _text.endswith(u"\n") and self._model.paragraphs[_new_pos[0]]._length() == 0:
        _new_style_name = self._model.paragraphs[_new_pos[0]].style_name  # Read style assigned to new paragraph.
        if _new_style_name and _new_style_name != _prev_style_name:
          self._pending_style = None  # Let _style_at resolve the new paragraph's next_style definition.
        else:
          self._pending_style = _style._clone(u"")  # Retain previous character style when staying in same style.
      else:
        self._pending_style = None  # Clear pending style after non-newline text insertion.
      self._pending_style_is_named = False
      self._schedule_view_sync(_new_pos, _new_pos)  # Defer buffer rebuild until GTK finishes signal unwind.
    _result = None
    return _result

#   def _on_buffer_insert_text(self, _buffer, _location, _text, _len):
#     # Intercept user text insertion, coalesce word typing or user actions, and schedule view re-render.
#     if not self._syncing_view:
#       _buffer.stop_emission_by_name("insert-text")
#       if not isinstance(_text, _unicode):
#         _text = _text.decode("utf-8", errors="replace")
#       _saved_pos = getattr(self, "_user_action_insert_pos", None)  # Check post-delete position inside compound action.
#       self._user_action_insert_pos = None  # Consume immediately so stale positions never leak.
#       if _saved_pos is not None and getattr(self, "_user_action_depth", 0) > 0:
#         _insert_para, _insert_offset = _saved_pos  # Use exact post-delete coordinates from _on_buffer_delete_range.
#       elif self._buffer.get_has_selection():
#         # _on_buffer_delete_range already deleted the selection in self._model; insert at its start.
#         _insert_para, _insert_offset = self._get_model_selection()[0]
#       else:
#         _insert_para, _insert_offset = self._iter_to_model_pos(_location)
#       if len(_text) == 1 and not _text.isspace():
#         _natural_key = ("insert_word", _insert_para)
#       else:
#         _natural_key = None
#       if getattr(self, "_user_action_depth", 0) > 0:
#         self._user_action_ops = getattr(self, "_user_action_ops", 0) + 1
#         self._user_action_tail_key = _natural_key
#       if getattr(self, "_user_action_depth", 0) > 0 and getattr(self, "_user_action_ops", 0) > 1:
#         _coalesce_key = ("user_action", getattr(self, "_user_action_id", 0))
#       else:
#         _coalesce_key = _natural_key
#       self._model._push_undo((_insert_para, _insert_offset), _coalesce_key)
#       _style = (
#         self._pending_style
#         if self._pending_style is not None
#         else self._model._style_at(_insert_para, _insert_offset)
#       )
#       if (self._pending_style is not None) and len(_text.strip(u"\n")) > 0:
#         self._model.paragraphs[_insert_para].style_name = None  # Clear named style when typing with manual overrides.
#       _new_pos = self._model._insert_text(_insert_para, _insert_offset, _text, _style)
#       # Preserve the active character style across a trailing newline into an empty paragraph.
#       if _text.endswith(u"\n") and self._model.paragraphs[_new_pos[0]]._length() == 0:
#         self._pending_style = _style._clone(u"")
#       else:
#         self._pending_style = None
#       self._schedule_view_sync(_new_pos, _new_pos)
#     return

  def _on_buffer_delete_range(self, _buffer, _start, _end):
    # Intercept backspace, delete, or cut operations and coalesce single-character word deletes or user actions.
    if not self._syncing_view:
      _buffer.stop_emission_by_name("delete-range")  # Prevent Gtk.TextBuffer from mutating directly.
      _start_pos = self._iter_to_model_pos(_start)  # Convert start TextIter to (para_index, offset).
      _end_pos = self._iter_to_model_pos(_end)  # Convert end TextIter to (para_index, offset).
      if _start_pos > _end_pos:
        _start_pos, _end_pos = _end_pos, _start_pos  # Normalize deletion bounds in forward document order.

      _start_line_off = _start.get_line_offset()  # Measure column offset to detect list marker deletion.
      _para_index = _start_pos[0]  # Target paragraph index where deletion begins.
      _marker_len = self._para_line_map[_para_index][1] if _para_index < len(self._para_line_map) else 0  # Read visual marker prefix width.
      if _start_pos[0] == _end_pos[0] and (_end_pos[1] - _start_pos[1]) == 1:
        _deleted_char = self._model.paragraphs[_para_index]._plain_text()[_start_pos[1]:_end_pos[1]]  # Inspect single deleted character.
        if len(_deleted_char) == 1 and not _deleted_char.isspace():
          _natural_key = ("delete_word", _para_index)  # Coalesce contiguous non-space deletes within the same paragraph.
        else:
          _natural_key = None  # Break undo coalescing on whitespace or multi-character deletes.
      else:
        _natural_key = None  # Break undo coalescing for multi-character or cross-paragraph deletions.
      if getattr(self, "_user_action_depth", 0) > 0:
        self._user_action_ops = getattr(self, "_user_action_ops", 0) + 1  # Count operations inside compound user action.
        self._user_action_tail_key = _natural_key  # Record trailing word key for subsequent typing.
      if getattr(self, "_user_action_depth", 0) > 0 and getattr(self, "_user_action_ops", 0) > 1:
        _coalesce_key = ("user_action", getattr(self, "_user_action_id", 0))  # Group compound actions (e.g., spellcheck replace).
      else:
        _coalesce_key = _natural_key  # Use single-operation word-coalescing key.
      self._model._push_undo(_end_pos, _coalesce_key)  # Snapshot model state before applying deletion.

      _replaced_style = None  # Capture styling at deletion start in case a compound action inserts replacement text.
      if getattr(self, "_user_action_depth", 0) > 0 and _start_pos != _end_pos:
        _replaced_style = self._model._style_at(*_start_pos)  # Preserve style of replaced word (e.g., GtkSpell correction).

      if _start_pos == _end_pos and _start_line_off <= _marker_len:
        if self._model.paragraphs[_para_index].list_style != "none":
          self._model._apply_paragraph_style(_para_index, _para_index, _list_style="none")  # Backspace on marker clears list style.
          _new_pos = (_para_index, 0)  # Place caret at start of un-listed paragraph.
        elif _para_index > 0:
          _prev_len = self._model.paragraphs[_para_index - 1]._length()  # Measure end offset of preceding paragraph.
          _new_pos = self._model._delete_range(_para_index - 1, _prev_len, _para_index, 0)  # Merge current paragraph into previous.
        else:
          _new_pos = (0, 0)  # Keep caret at document origin when already at top-left.
      else:
        _new_pos = self._model._delete_range(_start_pos[0], _start_pos[1], _end_pos[0], _end_pos[1])  # Delete selected model span.

      self._pending_style = _replaced_style  # Carry replaced span's style into any immediate compound insertion.
      if getattr(self, "_user_action_depth", 0) > 0:
        self._user_action_insert_pos = _new_pos  # Record exact post-delete position because GTK zeroes stopped delete iters.
      self._schedule_view_sync(_new_pos, _new_pos)  # Defer view refresh until GTK finishes processing the signal.
    return

#   def _on_buffer_begin_user_action(self, _buffer):
#     #  Track nested GTK user actions so multi-step edits (like spellcheck replacements) share one undo step.
#     if not self._syncing_view:
#       _depth = getattr(self, "_user_action_depth", 0)
#       if _depth == 0:
#         self._user_action_id = getattr(self, "_user_action_id", 0) + 1
#         self._user_action_ops = 0
#       self._user_action_depth = _depth + 1

#   def _on_buffer_end_user_action(self, _buffer):
#     #  Close an active GTK user action without breaking single-keystroke word coalescing.
#     if not self._syncing_view:
#       _depth = getattr(self, "_user_action_depth", 0)
#       if _depth > 0:
#         self._user_action_depth = _depth - 1
#       if getattr(self, "_user_action_depth", 0) == 0 and getattr(self, "_user_action_ops", 0) > 1:
#         self._model._last_undo_key = None

#   def _on_buffer_insert_text(self, _buffer, _location, _text, _len):
#     #  Intercept user text insertion, coalesce word typing or user actions, and schedule view re-render.
#     if not self._syncing_view:
#       _buffer.stop_emission_by_name("insert-text")
#       if not isinstance(_text, _unicode):
#         _text = _text.decode("utf-8", errors="replace")
#       if self._buffer.get_has_selection():
#         #  _on_buffer_delete_range already deleted the selection in self._model; insert at its start.
#         _insert_para, _insert_offset = self._get_model_selection()[0]
#       else:
#         _insert_para, _insert_offset = self._iter_to_model_pos(_location)
#       if getattr(self, "_user_action_depth", 0) > 0:
#         self._user_action_ops = getattr(self, "_user_action_ops", 0) + 1
#       if getattr(self, "_user_action_depth", 0) > 0 and getattr(self, "_user_action_ops", 0) > 1:
#         _coalesce_key = ("user_action", getattr(self, "_user_action_id", 0))
#       elif len(_text) == 1 and not _text.isspace():
#         _coalesce_key = ("insert_word", _insert_para)
#       else:
#         _coalesce_key = None
#       self._model._push_undo((_insert_para, _insert_offset), _coalesce_key)
#       _style = (
#         self._pending_style
#         if self._pending_style is not None
#         else self._model._style_at(_insert_para, _insert_offset)
#       )
#       _new_pos = self._model._insert_text(_insert_para, _insert_offset, _text, _style)
#       #  Preserve the active character style across a trailing newline into an empty paragraph.
#       if _text.endswith(u"\n") and self._model.paragraphs[_new_pos[0]]._length() == 0:
#         self._pending_style = _style._clone(u"")
#       else:
#         self._pending_style = None
#       self._schedule_view_sync(_new_pos, _new_pos)

#   def _on_buffer_delete_range(self, _buffer, _start, _end):
#     #  Intercept backspace, delete, or cut operations and coalesce single-character word deletes or user actions.
#     if not self._syncing_view:
#       _buffer.stop_emission_by_name("delete-range")
#       _start_pos = self._iter_to_model_pos(_start)
#       _end_pos = self._iter_to_model_pos(_end)
#       if _start_pos > _end_pos:
#         _start_pos, _end_pos = _end_pos, _start_pos

#       _start_line_off = _start.get_line_offset()
#       _para_index = _start_pos[0]
#       _marker_len = self._para_line_map[_para_index][1] if _para_index < len(self._para_line_map) else 0
#       if getattr(self, "_user_action_depth", 0) > 0:
#         self._user_action_ops = getattr(self, "_user_action_ops", 0) + 1
#       if getattr(self, "_user_action_depth", 0) > 0 and getattr(self, "_user_action_ops", 0) > 1:
#         _coalesce_key = ("user_action", getattr(self, "_user_action_id", 0))
#       elif _start_pos[0] == _end_pos[0] and (_end_pos[1] - _start_pos[1]) == 1:
#         _deleted_char = self._model.paragraphs[_para_index]._plain_text()[_start_pos[1]:_end_pos[1]]
#         if len(_deleted_char) == 1 and not _deleted_char.isspace():
#           _coalesce_key = ("delete_word", _para_index)
#         else:
#           _coalesce_key = None
#       else:
#         _coalesce_key = None
#       self._model._push_undo(_end_pos, _coalesce_key)

#       if _start_pos == _end_pos and _start_line_off <= _marker_len:
#         if self._model.paragraphs[_para_index].list_style != "none":
#           self._model._apply_paragraph_style(_para_index, _para_index, _list_style="none")
#           _new_pos = (_para_index, 0)
#         elif _para_index > 0:
#           _prev_len = self._model.paragraphs[_para_index - 1]._length()
#           _new_pos = self._model._delete_range(_para_index - 1, _prev_len, _para_index, 0)
#         else:
#           _new_pos = (0, 0)
#       else:
#         _new_pos = self._model._delete_range(_start_pos[0], _start_pos[1], _end_pos[0], _end_pos[1])

#       self._pending_style = None
#       self._schedule_view_sync(_new_pos, _new_pos)

  def _on_font_combo_changed(self, _widget):
    # Apply the selected font family to selected markers, selected text, or upcoming typing style.
    if not self._updating_toolbar:
      _family = _widget.get_active_text()
      if _family:
        self._apply_selected_char_attrs(font=_family)
    return

  def _on_size_combo_changed(self, _widget):
    # Apply the selected point size to selected markers, selected text, or upcoming typing style.
    if not self._updating_toolbar:
      _size_txt = _widget.get_active_text()  # Read chosen font size string from combo box.
      if _size_txt:
        self._apply_selected_char_attrs(size=float(_size_txt))
    return

  def _on_align_toggled(self, _widget, _align):
    # Apply the selected paragraph alignment across all paragraphs in the selection.
    if not self._updating_toolbar and _widget.get_active():
      _start_pos, _end_pos = self._get_model_selection()  # Determine the range of paragraphs spanned by the active selection.
      self._model._push_undo(_start_pos)  # Save an undo snapshot before modifying paragraph alignment.
      self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _align=_align)
      self._sync_view_from_model(_start_pos, _end_pos)  # Refresh the view while preserving the current selection.
    return

  def _on_list_combo_changed(self, _widget):
    # Apply the list style selected in the formatting toolbar's list combo box.
    if not self._updating_toolbar:
      _tree_iter = _widget.get_active_iter()  # Fetch active row iterator from the combo model.
      if _tree_iter is not None:
        _model = _widget.get_model()
        _code = _model.get_value(_tree_iter, 0)  # Read internal list style code from column 0.
        _start_pos, _end_pos = self._get_model_selection()
        self._model._push_undo(_start_pos)  # Save an undo snapshot before modifying list formatting.
        self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_code, _list_start=1)
        self._sync_view_from_model(_start_pos, _end_pos)  # Refresh the view while preserving selection.
    return

  def _on_tabs_dialog(self, _widget):
    # Display the Tabs formatting dialog with taller list, disabled Alignment combo, and aligned button row.
    (_start_para, _start_offset), (_end_para, _end_offset) = self._get_model_selection()  # Fetch selection bounds.
    _first_para = self._model.paragraphs[_start_para]  # Read initial tab stops from first selected paragraph.
    _working_stops = list(getattr(_first_para, "tab_stops", []))  # Maintain editable copy of (twips, align) tuples.
    _max_in = round(
      max(1.0, float(self._model.paper_width - self._model.margin_left - self._model.margin_right) / 1440.0), 4
    )  # Compute maximum printable width in inches for the position spinner.

    _dialog = Gtk.Dialog(title="Tabs", parent=self, flags=Gtk.DialogFlags.MODAL)  # Create modal Tabs dialog.
    _dialog.set_default_size(520, -1)  # Match dialog width across Font, Paragraph, and List dialogs.
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)  # Bind Enter key to confirm dialog changes.

    _cancel_button = _dialog.get_widget_for_response(Gtk.ResponseType.CANCEL)  # Retrieve generated Cancel button.
    _ok_button = _dialog.get_widget_for_response(Gtk.ResponseType.OK)  # Retrieve generated OK button.
    _action_area = _dialog.get_action_area()  # Fetch standard dialog action area container.
    _action_area.remove(_cancel_button)  # Detach Cancel from theme-padded action area.
    _action_area.remove(_ok_button)  # Detach OK from theme-padded action area.
    _action_area.set_no_show_all(True)  # Prevent empty action area from adding bottom padding.
    _action_area.hide()

    # Single bottom button row with Add/Delete on the left and Cancel/OK on the right so all buttons line up.
    _bottom_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    _bottom_row.set_hexpand(True)
    _add_button = Gtk.Button.new_with_mnemonic("_Add")
    _delete_button = Gtk.Button.new_with_mnemonic("_Delete")
    _add_button.set_size_request(91, -1)
    _delete_button.set_size_request(91, -1)
    _cancel_button.set_size_request(92, -1)
    _ok_button.set_size_request(92, -1)
    _bottom_row.pack_start(_add_button, False, False, 0)
    _bottom_row.pack_start(_delete_button, False, False, 0)
    _bottom_spacer = Gtk.Box()
    _bottom_spacer.set_hexpand(True)
    _bottom_row.pack_start(_bottom_spacer, True, True, 0)
    _bottom_row.pack_start(_cancel_button, False, False, 0)
    _bottom_row.pack_start(_ok_button, False, False, 0)

    _content = _dialog.get_content_area()
    _content.set_spacing(14)  # Separate main two-column layout from bottom button row.
    _content.set_margin_top(12)
    _content.set_margin_bottom(12)
    _content.set_margin_start(14)
    _content.set_margin_end(14)

    _columns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=24)  # Split into left list and right controls.
    _content.pack_start(_columns, True, True, 0)

    # Left column: "Tabs" bold heading and taller scrollable list of positions.
    _left_col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    _columns.pack_start(_left_col, False, False, 0)

    _tabs_hdr = Gtk.Label(xalign=0.0)
    _tabs_hdr.set_markup("<b>Tabs</b>")
    _left_col.pack_start(_tabs_hdr, False, False, 0)

    _scrolled_list = Gtk.ScrolledWindow()
    _scrolled_list.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
    _scrolled_list.set_shadow_type(Gtk.ShadowType.IN)
    _scrolled_list.set_size_request(190, 135)
    _tab_listbox = Gtk.ListBox()
    _tab_listbox.set_selection_mode(Gtk.SelectionMode.SINGLE)
    _scrolled_list.add(_tab_listbox)
    _left_col.pack_start(_scrolled_list, True, True, 0)

    # Right column: Position spinner and disabled Alignment dropdown (still updated when selecting a tab row).
    _right_grid = Gtk.Grid()
    _right_grid.set_row_spacing(10)
    _right_grid.set_column_spacing(12)
    _right_grid.set_margin_top(22)
    _right_grid.set_hexpand(True)
    _right_grid.set_halign(Gtk.Align.END)
    _columns.pack_start(_right_grid, True, True, 0)

    _pos_label = Gtk.Label(label="Position:", xalign=0.0)
    _pos_adj = Gtk.Adjustment(value=0.0, lower=0.0, upper=_max_in, step_increment=0.125, page_increment=0.5)
    _pos_spin = Gtk.SpinButton(adjustment=_pos_adj, climb_rate=0.0, digits=4)
    _pos_spin.set_numeric(False)  # Allow blank text in trailing empty tab slot.
    _pos_spin.set_snap_to_ticks(False)  # Never snap arbitrary decimal positions to step ticks.
    _pos_spin.set_update_policy(Gtk.SpinButtonUpdatePolicy.IF_VALID)  # Ignore invalid/blank text during internal updates.
    _pos_spin.set_size_request(150, -1)
    _right_grid.attach(_pos_label, 0, 0, 1, 1)
    _right_grid.attach(_pos_spin, 1, 0, 1, 1)

    _align_label = Gtk.Label(label="Alignment:", xalign=0.0)
    _align_combo = Gtk.ComboBoxText()
    _align_combo.set_size_request(150, -1)
    for _align_id, _align_text in [
      ("left", "Left"),
      ("center", "Centre"),
      ("right", "Right"),
      ("decimal", "Decimal")
    ]:
      _align_combo.append(_align_id, _align_text)
    _align_combo.set_active_id(_working_stops[0][1] if _working_stops else "left")
    _align_combo.set_sensitive(False)  # Disable interactive selection while keeping live row-selection updates.
    _right_grid.attach(_align_label, 0, 1, 1, 1)
    _right_grid.attach(_align_combo, 1, 1, 1, 1)
    _syncing_list = [False]  # Guard against recursive callbacks while rebuilding rows or syncing widgets.
    def _on_pos_focus_out(_widget, _event):
      # Prevent GtkSpinButton focus-out from rewriting or rounding typed text before Add or OK runs.
      _raw = _pos_spin.get_text().strip()
      if _raw:
        try:
          _val = max(0.0, min(_max_in, float(_raw)))
          _pos_adj.set_value(_val)
        except ValueError:
          pass
      _stop_default = True
      return _stop_default

    def _parse_pos_twips():
      # Parse the current Position entry text into clamped twips, or return None if blank or invalid.
      _raw_text = _pos_spin.get_text().strip()
      if not _raw_text:
        _parsed = None
      else:
        try:
          _typed_in = max(0.0, min(_max_in, float(_raw_text)))
          _parsed = max(0, int(round(_typed_in * 1440.0)))
        except ValueError:
          _parsed = None
      return _parsed

    def _refresh_tab_list(_select_twips=None):
      # Rebuild Gtk.ListBox rows from _working_stops plus a trailing empty slot, and select _select_twips or the empty slot.
      _syncing_list[0] = True
      _working_stops.sort(key=lambda _item: _item[0])
      for _child in _tab_listbox.get_children():
        _tab_listbox.remove(_child)
      _target_row = None
      for _stop_twips, _stop_align in _working_stops:
        _row = Gtk.ListBoxRow()
        _row._stop_data = (_stop_twips, _stop_align)
        _inches_str = format(float(_stop_twips) / 1440.0, ".4f") + "in"
        _row_lbl = Gtk.Label(label=_inches_str, xalign=0.0)
        _row_lbl.set_margin_start(6)
        _row_lbl.set_margin_end(6)
        _row_lbl.set_margin_top(3)
        _row_lbl.set_margin_bottom(3)
        _row.add(_row_lbl)
        _tab_listbox.add(_row)
        if _select_twips is not None and _stop_twips == _select_twips:
          _target_row = _row

      # Append a trailing empty row representing the next free tab slot.
      _empty_row = Gtk.ListBoxRow()
      _empty_row._stop_data = None
      _empty_lbl = Gtk.Label(label=" ", xalign=0.0)
      _empty_lbl.set_margin_start(6)
      _empty_lbl.set_margin_end(6)
      _empty_lbl.set_margin_top(3)
      _empty_lbl.set_margin_bottom(3)
      _empty_row.add(_empty_lbl)
      _tab_listbox.add(_empty_row)
      if _target_row is None:
        _target_row = _empty_row

      _tab_listbox.show_all()
      _tab_listbox.select_row(_target_row)
      if _target_row._stop_data is None:
        _pos_adj.set_value(0.0)
        _pos_spin.set_text("")
        _align_combo.set_active_id("left")
        _delete_button.set_sensitive(False)
      else:
        _stop_twips, _stop_align = _target_row._stop_data
        _pos_spin.set_value(round(float(_stop_twips) / 1440.0, 4))
        _align_combo.set_active_id(_stop_align if _stop_align in ("left", "center", "right", "decimal") else "left")
        _delete_button.set_sensitive(True)
      _syncing_list[0] = False
      _done = None
      return _done

    def _on_row_selected(_listbox, _row):
      # Populate Position spinner when an existing stop is clicked, or clear it when the empty row is clicked.
      if not _syncing_list[0]:
        _syncing_list[0] = True
        if _row is not None and getattr(_row, "_stop_data", None) is not None:
          _stop_twips, _stop_align = _row._stop_data
          _pos_spin.set_value(round(float(_stop_twips) / 1440.0, 4))
          _align_combo.set_active_id(_stop_align if _stop_align in ("left", "center", "right", "decimal") else "left")
          _delete_button.set_sensitive(True)
        else:
          _pos_adj.set_value(0.0)
          _pos_spin.set_text("")
          _align_combo.set_active_id("left")
          _delete_button.set_sensitive(False)
          _pos_spin.grab_focus()
        _syncing_list[0] = False
      _done = None
      return _done

    def _on_add_clicked(_btn):
      # Add or replace a Left tab stop from the Position entry, then select the next empty list row.
      _new_twips = _parse_pos_twips()
      if _new_twips is not None:
        _filtered = [(_p, _a) for (_p, _a) in _working_stops if _p != _new_twips]
        del _working_stops[:]
        _working_stops.extend(_filtered)
        _working_stops.append((_new_twips, "left"))
        _refresh_tab_list(None)
      _pos_spin.grab_focus()
      _done = None
      return _done

    def _on_delete_clicked(_btn):
      # Remove the currently selected tab stop from _working_stops and select the empty row.
      _selected_row = _tab_listbox.get_selected_row()
      if _selected_row is not None and getattr(_selected_row, "_stop_data", None) is not None:
        _rem_twips = _selected_row._stop_data[0]
        _filtered = [(_p, _a) for (_p, _a) in _working_stops if _p != _rem_twips]
        del _working_stops[:]
        _working_stops.extend(_filtered)
        _refresh_tab_list(None)
      _pos_spin.grab_focus()
      _done = None
      return _done

    _pos_spin.connect("focus-out-event", _on_pos_focus_out)
    _tab_listbox.connect("row-selected", _on_row_selected)
    _pos_spin.connect("activate", _on_add_clicked)
    _add_button.connect("clicked", _on_add_clicked)
    _delete_button.connect("clicked", _on_delete_clicked)
    _refresh_tab_list(None)  # Select the first empty slot at the bottom on open so typing + Add works immediately.
    _content.pack_start(_bottom_row, False, False, 0)  # Place Add/Delete and Cancel/OK in one aligned bottom row.
    _dialog.show_all()
    _ok_button.grab_default()  # Ensure OK remains the default Enter-key target after re-packing.
    _pos_spin.grab_focus()

    if _dialog.run() == Gtk.ResponseType.OK:
      _final_stops = list(_working_stops)  # Copy committed stops without mutating _working_stops prior to OK.
      _pending_twips = _parse_pos_twips()  # Include any non-zero position typed in Position if not already defined.
      if _pending_twips is not None and _pending_twips > 0:
        if not any(_p == _pending_twips for (_p, _a) in _final_stops):
          _final_stops.append((_pending_twips, "left"))
      _final_stops.sort(key=lambda _item: _item[0])
      _orig_stops = list(getattr(_first_para, "tab_stops", []))
      _any_diff = (_final_stops != _orig_stops) or any(
        list(getattr(self._model.paragraphs[_idx], "tab_stops", [])) != _final_stops
        for _idx in range(_start_para, _end_para + 1)
      )
      if _any_diff:
        self._model._push_undo((_start_para, _start_offset))
        self._model._apply_paragraph_style(_start_para, _end_para, _tab_stops=_final_stops)
        self._sync_view_from_model((_end_para, _end_offset), (_start_para, _start_offset))

    _dialog.destroy()
    _result = None
    return _result

  def _on_textview_button_press(self, _textview, _event):
    # Temporarily detach GtkSpell on right-click when the word under cursor has non-standard glyphs or digits.
    if _event.button == 3 and self._spell_checker is not None:
      _buf_x, _buf_y = _textview.window_to_buffer_coords(
        Gtk.TextWindowType.WIDGET, int(_event.x), int(_event.y)
      )  # Convert widget click coordinates to text buffer coordinates.
      _hit = _textview.get_iter_at_location(_buf_x, _buf_y)  # Locate text iterator under the mouse pointer.
      _iter = _hit[1] if isinstance(_hit, tuple) else _hit  # Unpack (bool, TextIter) tuple returned by GTK3.
      _start_iter = _iter.copy()
      _end_iter = _iter.copy()
      if not _start_iter.starts_word():
        _start_iter.backward_word_start()  # Expand backward to the start of the clicked word.
      if not _end_iter.ends_word():
        _end_iter.forward_word_end()  # Expand forward to the end of the clicked word.
      _word_text = self._buffer.get_text(_start_iter, _end_iter, False)  # Read clicked word text.
      if not isinstance(_word_text, _unicode):
        _word_text = _word_text.decode("utf-8", errors="replace")  # Decode UTF-8 bytes to Unicode in Python 2.
      _has_unsafe = any(
        _char.isdigit() or ord(_char) > 0x02AF for _char in _word_text
      )  # Detect digits or Unicode modifier/symbol glyphs that crash Aspell on suggest.
      if _has_unsafe:
        _checker = self._spell_checker  # Capture active checker reference before detaching.
        _checker.detach()  # Prevent GtkSpell from calling Aspell suggest during this context popup.

        def _reattach_spellchecker():
          # Re-attach GtkSpell after the context menu has opened.
          if self._spell_checker is _checker:
            _checker.attach(self._textview)  # Restore live spellcheck underlines after popup creation.
          _done = False  # Return False so GLib runs this callback once.
          return _done

        GLib.idle_add(_reattach_spellchecker, priority=GLib.PRIORITY_DEFAULT_IDLE)  # Re-attach after popup opens.
    _result = False  # Allow standard GTK button-press and context-popup handling to proceed.
    return _result

  def _on_textview_key_press(self, _widget, _event):
    # Handle CUA clipboard shortcuts (Shift+Del, Ctrl+Ins, Shift+Ins) and Backspace/Delete/Left across markers.
    _handled = False
    _keyval = _event.keyval
    _shift_held = bool(_event.state & Gdk.ModifierType.SHIFT_MASK)
    _ctrl_held = bool(_event.state & Gdk.ModifierType.CONTROL_MASK)
    _bounds = self._buffer.get_selection_bounds()

    if _keyval == Gdk.KEY_Delete and _shift_held and not _ctrl_held:
      self._on_cut(_widget)
      _handled = True
    elif _keyval == Gdk.KEY_Insert and _ctrl_held and not _shift_held:
      self._on_copy(_widget)
      _handled = True
    elif _keyval == Gdk.KEY_Insert and _shift_held and not _ctrl_held:
      self._on_paste(_widget)
      _handled = True
    elif _keyval in (Gdk.KEY_BackSpace, Gdk.KEY_Delete) and len(_bounds) == 2:
      _start_pos, _end_pos = self._get_model_selection()
      if _start_pos != _end_pos:
        self._model._push_undo(_start_pos)
        _new_pos = self._model._delete_range(*(_start_pos + _end_pos))
        self._pending_style = None
        self._pending_style_is_named = False
        self._sync_view_from_model(_new_pos, _new_pos)
      _handled = True
    elif _keyval in (Gdk.KEY_BackSpace, Gdk.KEY_Delete, Gdk.KEY_Left) and len(_bounds) != 2:
      _insert_iter = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _para_index = _insert_iter.get_line()
      if 0 <= _para_index < len(self._model.paragraphs):
        _para = self._model.paragraphs[_para_index]
        _marker_len = self._para_line_map[_para_index][1] if _para_index < len(self._para_line_map) else 0
        _line_offset = _insert_iter.get_line_offset()
        _off = max(0, _line_offset - _marker_len)
        if _keyval == Gdk.KEY_Left and not _shift_held and _marker_len > 0 and _line_offset <= _marker_len:
          if _para_index > 0:
            # Wrap Left arrow from start of list item text to end of previous paragraph.
            _prev_len = self._model.paragraphs[_para_index - 1]._length()
            _target_iter = self._model_pos_to_iter(_para_index - 1, _prev_len)
            self._buffer.place_cursor(_target_iter)
          _handled = True
        elif _keyval == Gdk.KEY_BackSpace and _para.list_style != "none" and _line_offset <= _marker_len:
          self._model._push_undo((_para_index, 0))
          if _para_index == 0:
            # At the very top of the document, Backspace removes the list marker.
            self._model._apply_paragraph_style(0, 0, _list_style="none")
            self._sync_view_from_model((0, 0), (0, 0))
          else:
            _prev_para = self._model.paragraphs[_para_index - 1]
            if _prev_para._length() == 0 and _prev_para.list_style == "none":
              # If the line above is blank, delete the blank line and shift this list item up.
              del self._model.paragraphs[_para_index - 1]
              self._model.modified = True
              self._sync_view_from_model((_para_index - 1, 0), (_para_index - 1, 0))
            else:
              # Otherwise remove the marker and newline, appending text to the previous paragraph.
              _new_pos = self._model._delete_range(_para_index - 1, _prev_para._length(), _para_index, 0)
              self._sync_view_from_model(_new_pos, _new_pos)
          _handled = True
        elif _keyval == Gdk.KEY_Delete and _off == _para._length() and _para_index + 1 < len(self._model.paragraphs):
          _next_para = self._model.paragraphs[_para_index + 1]
          if _next_para.list_style != "none":
            self._model._push_undo((_para_index, _off))
            if _para._length() == 0 and _para.list_style == "none":
              del self._model.paragraphs[_para_index]
              self._model.modified = True
              self._sync_view_from_model((_para_index, 0), (_para_index, 0))
            else:
              _new_pos = self._model._delete_range(_para_index, _off, _para_index + 1, 0)
              self._sync_view_from_model(_new_pos, _new_pos)
            _handled = True
    _result = _handled
    return _result

  def _on_buffer_mark_set(self, _buffer, _location, _mark):
    # Keep cursor out of protected list markers, break undo coalescing, sync toolbar, and redraw ruler.
    if not self._syncing_view and _mark.get_name() == "insert":
      if len(self._buffer.get_selection_bounds()) != 2:
        _para_index = _location.get_line()
        if 0 <= _para_index < len(self._para_line_map):
          _marker_len = self._para_line_map[_para_index][1]
          if _marker_len > 0 and _location.get_line_offset() < _marker_len:
            _res = self._buffer.get_iter_at_line_offset(_para_index, _marker_len)
            _fixed_it = _res[1] if isinstance(_res, tuple) else _res
            self._syncing_view = True
            try:
              self._buffer.place_cursor(_fixed_it)
            finally:
              self._syncing_view = False
      GLib.idle_add(self._ensure_cursor_visible)
      self._model._last_undo_key = None
      self._pending_style = None
      self._pending_style_is_named = False
      self._sync_toolbar_to_cursor()
      if getattr(self, "_ruler_bar", None) is not None:
        self._ruler_bar.queue_draw()  # Refresh ruler tab stops when moving between paragraphs.

  def _on_toggle_show_hidden(self, _widget):
    #  Toggle visibility of hidden text (\v) in the editor with grey text and a subtle light-grey underline.
    _show_hidden = _widget.get_active()
    _tag_table = self._buffer.get_tag_table()
    _hidden_tag = _tag_table.lookup("hidden")
    if _hidden_tag is not None:
      _tag_count = _tag_table.get_size()
      if _tag_count > 0:
        _hidden_tag.set_priority(_tag_count - 1)  # Ensure hidden styling overrides per-run foreground/underline tags.
      _hidden_tag.set_property("invisible", not _show_hidden)
      if _show_hidden:
        _hidden_tag.set_property("foreground", "#777777")
        _hidden_tag.set_property("foreground-set", True)
        _ul_rgba = Gdk.RGBA()
        _ul_rgba.red, _ul_rgba.green, _ul_rgba.blue, _ul_rgba.alpha = (0.65, 0.65, 0.65, 1.0)
        _hidden_tag.set_property("underline", Pango.Underline.LOW)
        _hidden_tag.set_property("underline-set", True)
        _hidden_tag.set_property("underline-rgba", _ul_rgba)
        _hidden_tag.set_property("underline-rgba-set", True)
      else:
        _hidden_tag.set_property("foreground-set", False)
        _hidden_tag.set_property("underline-set", False)
        _hidden_tag.set_property("underline-rgba-set", False)
    _result = None
    return _result

  def _on_undo(self, _widget=None):
    # Revert the document to the previous undo snapshot, refresh styles, and re-render the view.
    _current_pos, _ = self._get_model_selection()  # Capture current cursor position for redo snapshot.
    _restored_pos = self._model._undo(_current_pos)  # Restore previous paragraphs, page geometry, and styles.
    if _restored_pos is not None:
      self._pending_style = None  # Clear any transient pending character style.
      self._pending_style_is_named = False  # Reset pending named style flag.
      self._rebuild_style_combo()  # Refresh toolbar style dropdown in case styles were created or deleted.
      self._sync_view_from_model(_restored_pos, _restored_pos)  # Re-render document view at restored cursor.
    _result = None
    return _result

  def _on_redo(self, _widget=None):
    # Re-apply the next snapshot from the redo stack, refresh styles, and re-render the view.
    _current_pos, _ = self._get_model_selection()  # Capture current cursor position for undo snapshot.
    _restored_pos = self._model._redo(_current_pos)  # Re-apply undone paragraphs, page geometry, and styles.
    if _restored_pos is not None:
      self._pending_style = None  # Clear any transient pending character style.
      self._pending_style_is_named = False  # Reset pending named style flag.
      self._rebuild_style_combo()  # Refresh toolbar style dropdown in case styles were created or deleted.
      self._sync_view_from_model(_restored_pos, _restored_pos)  # Re-render document view at restored cursor.
    _result = None
    return _result

  def _on_cut(self, _widget):
    # Copy selected model text to the GTK clipboard and delete the selection from the model.
    self._on_copy(_widget)
    _start_pos, _end_pos = self._get_model_selection()
    if _start_pos != _end_pos:
      self._model._push_undo(_start_pos)
      _new_pos = self._model._delete_range(*(_start_pos + _end_pos))
      self._sync_view_from_model(_new_pos, _new_pos)

  def _on_context_popup(self, _textview, _popup):
    # Insert "Paste Unformatted" after "Paste" in the editor right-click menu.
    if isinstance(_popup, Gtk.Menu):
      _clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
      _item = Gtk.MenuItem.new_with_mnemonic("Paste _Unformatted")
      _item.set_sensitive(bool(_clipboard.wait_for_text()))
      _item.connect("activate", self._on_paste_text)
      _item.show()

      _children = _popup.get_children()
      _insert_idx = len(_children)
      _idx = 0
      _found = False
      while _idx < len(_children) and not _found:
        _child = _children[_idx]
        if isinstance(_child, Gtk.MenuItem) and (_child.get_label() or "").replace("_", "") == "Paste":
          _insert_idx = _idx + 1
          _found = True
        _idx += 1

      _popup.insert(_item, _insert_idx)
    return

  def _on_copy(self, _widget):
    # Copy selected paragraph metadata, styled run slices, and plain text to the clipboard.
    _start_pos, _end_pos = self._get_model_selection()  # Fetch ordered selection start and end coordinates.
    if _start_pos != _end_pos:
      _plain_chunks = []  # Collect per-paragraph plain text strings for system clipboard.
      _styled_paragraphs = []  # Collect rich paragraph dictionaries for internal formatted paste.
      for _para_index in range(_start_pos[0], _end_pos[0] + 1):
        _paragraph_item = self._model.paragraphs[_para_index]  # Fetch paragraph spanned by selection.
        _paragraph_text = _paragraph_item._plain_text()  # Extract unformatted text of paragraph.
        _slice_from = _start_pos[1] if _para_index == _start_pos[0] else 0  # Clamp slice start to selection.
        _slice_to = _end_pos[1] if _para_index == _end_pos[0] else len(_paragraph_text)  # Clamp slice end.
        _plain_chunks.append(_paragraph_text[_slice_from:_slice_to])  # Append selected plain text slice.
        _copied_runs = []  # Collect cloned styled runs overlapping the selection slice.
        _run_cursor = 0  # Track cumulative character offset across paragraph runs.
        for _run in _paragraph_item.runs:
          _run_end = _run_cursor + len(_run.text)  # Compute end offset of current run.
          _overlap_start = max(_slice_from, _run_cursor)  # Find start of overlap between run and selection.
          _overlap_end = min(_slice_to, _run_end)  # Find end of overlap between run and selection.
          if _overlap_start < _overlap_end:
            _segment = _run.text[_overlap_start - _run_cursor:_overlap_end - _run_cursor]  # Slice overlapping text.
            _copied_runs.append(_run._clone(_segment))  # Clone run styling onto sliced text.
          _run_cursor = _run_end  # Advance offset to start of next run.
        _marker_template = getattr(_paragraph_item, "list_marker_style", None)
        _para_meta = {
          "style_name": getattr(_paragraph_item, "style_name", None),
          "align": _paragraph_item.align,
          "list_style": _paragraph_item.list_style,
          "list_start": _paragraph_item.list_start,
          "list_marker_style": _marker_template._clone(u"") if _marker_template is not None else None,
          "left_indent": _paragraph_item.left_indent,
          "first_indent": _paragraph_item.first_indent,
          "right_indent": _paragraph_item.right_indent,
          "space_before": _paragraph_item.space_before,
          "space_after": _paragraph_item.space_after,
          "line_spacing": _paragraph_item.line_spacing,
          "page_break_before": _paragraph_item.page_break_before,
          "keep": _paragraph_item.keep,
          "keep_next": _paragraph_item.keep_next,
          "tab_stops": list(_paragraph_item.tab_stops),
          "runs": _copied_runs
        }  # Snapshot paragraph style, geometry, list state, marker style, spacing, pagination flags, and runs.
        _styled_paragraphs.append(_para_meta)  # Append paragraph snapshot to internal clipboard cache.

      _plain_text = u"\n".join(_plain_chunks)  # Join selected paragraph lines with newlines.
      self._clipboard_text = _plain_text  # Cache plain text to verify external clipboard ownership on paste.
      self._clipboard_runs = _styled_paragraphs  # Cache rich paragraph slices for internal paste.
      _clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)  # Acquire primary GTK clipboard.
      _clipboard.set_text(_plain_text, -1)  # Publish plain text representation to system clipboard.
    return

  def _on_paste(self, _widget):
    # Paste paragraph metadata and styled run slices on internal copy, or plain text externally.
    _clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)  # Acquire primary GTK clipboard.
    _clipboard_text = _clipboard.wait_for_text()  # Read current clipboard text synchronously.
    if _clipboard_text:
      if not isinstance(_clipboard_text, _unicode):
        _clipboard_text = _clipboard_text.decode("utf-8", errors="replace")  # Decode UTF-8 bytes to Unicode.
      _normalized_clipboard = _clipboard_text.replace(u"\r\n", u"\n").replace(u"\r", u"\n")  # Normalize line endings.
      _start_pos, _end_pos = self._get_model_selection()  # Fetch active selection bounds.
      self._model._push_undo(_start_pos)  # Save undo snapshot before mutating model.
      if _start_pos != _end_pos:
        _insert_para, _insert_offset = self._model._delete_range(*(_start_pos + _end_pos))  # Replace selection.
      else:
        _insert_para, _insert_offset = _start_pos  # Insert at collapsed caret position.

      _cached_text = getattr(self, "_clipboard_text", None)  # Fetch last internally copied plain text.
      _cached_paragraphs = getattr(self, "_clipboard_runs", None)  # Fetch cached rich paragraph snapshots.
      if _cached_text is not None:
        _normalized_cached = _cached_text.replace(u"\r\n", u"\n").replace(u"\r", u"\n")  # Normalize cached text.
      else:
        _normalized_cached = None  # Indicate no internal copy cache exists.

      if _cached_paragraphs is not None and _normalized_cached == _normalized_clipboard:
        _target_was_empty = self._model.paragraphs[_insert_para]._length() == 0  # Check if target line was blank.
        _cursor_para = _insert_para  # Track active paragraph index while replaying slices.
        _cursor_offset = _insert_offset  # Track active character offset while replaying slices.
        for _slice_index, _para_meta in enumerate(_cached_paragraphs):
          if _slice_index > 0:
            _cursor_para, _cursor_offset = self._model._insert_text(
              _cursor_para, _cursor_offset, u"\n", self._pending_style
            )  # Split paragraph for each subsequent copied paragraph.
          _target_para = self._model.paragraphs[_cursor_para]  # Target paragraph receiving pasted content.
          if _slice_index > 0 or _target_was_empty or len(_cached_paragraphs) > 1:
            _target_para.style_name = _para_meta.get("style_name", None)  # Restore copied named paragraph style.
            _target_para.align = _para_meta["align"]  # Restore copied paragraph alignment.
            _target_para.list_style = _para_meta["list_style"]  # Restore copied list style.
            _target_para.list_start = _para_meta["list_start"]  # Restore copied list starting number.
            _copied_marker = _para_meta.get("list_marker_style", None)
            _target_para.list_marker_style = _copied_marker._clone(u"") if _copied_marker is not None else None
            _target_para.left_indent = _para_meta["left_indent"]  # Restore copied left indentation.
            _target_para.first_indent = _para_meta["first_indent"]  # Restore copied first-line indentation.
            _target_para.right_indent = _para_meta.get("right_indent", 0)  # Restore copied right indentation.
            _target_para.space_before = _para_meta.get("space_before", 0)  # Restore copied space-before twips.
            _target_para.space_after = _para_meta.get("space_after", 0)  # Restore copied space-after twips.
            _target_para.line_spacing = _para_meta.get("line_spacing", 240)  # Restore copied line spacing.
            _target_para.page_break_before = _para_meta.get("page_break_before", False)  # Restore page-break flag.
            _target_para.keep = _para_meta.get("keep", False)  # Restore keep-lines-together flag.
            _target_para.keep_next = _para_meta.get("keep_next", False)  # Restore keep-with-next flag.
            _target_para.tab_stops = list(_para_meta.get("tab_stops", []))  # Restore copied custom tab stops.
          else:
            _target_para.style_name = None  # Clear named style when splicing runs into an existing paragraph.
          for _run in _para_meta["runs"]:
            if len(_run.text) > 0:
              _cursor_para, _cursor_offset = self._model._insert_text(
                _cursor_para, _cursor_offset, _run.text, _run._clone(u"")
              )  # Insert each styled run slice into target paragraph.
        _new_pos = (_cursor_para, _cursor_offset)  # Record final caret position after rich paste.
      else:
        _new_pos = self._model._insert_text(
          _insert_para, _insert_offset, _normalized_clipboard, self._pending_style
        )  # Insert plain external clipboard text using active typing style.

      self._pending_style = None  # Clear transient typing style after paste completes.
      self._pending_style_is_named = False
      self._sync_view_from_model(_new_pos, _new_pos)  # Re-render text view and place caret at end of pasted text.
    _result = None
    return _result

  def _on_paste_text(self, _widget):
    # Paste plain text from the clipboard, normalizing Unicode super/subscript glyphs to ASCII.
    _clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
    _clipboard_text = _clipboard.wait_for_text()
    if _clipboard_text:
      if not isinstance(_clipboard_text, _unicode):
        _clipboard_text = _clipboard_text.decode("utf-8", errors="replace")  # Decode UTF-8 bytes to Unicode.
      _super_sub_map = {
        u"\u1d2c": u"A", u"\u1d2e": u"B", u"\u1d30": u"D", u"\u1d31": u"E", u"\u1d33": u"G",
        u"\u1d34": u"H", u"\u1d35": u"I", u"\u1d36": u"J", u"\u1d37": u"K", u"\u1d38": u"L",
        u"\u1d39": u"M", u"\u1d3a": u"N", u"\u1d3c": u"O", u"\u1d3e": u"P", u"\u1d3f": u"R",
        u"\u1d40": u"T", u"\u1d41": u"U", u"\u1d42": u"W", u"\u1d43": u"a", u"\u1d47": u"b",
        u"\u1d9c": u"c", u"\u1d48": u"d", u"\u1d49": u"e", u"\u1da0": u"f", u"\u1d4d": u"g",
        u"\u02b0": u"h", u"\u2071": u"i", u"\u02b2": u"j", u"\u1d4f": u"k", u"\u02e1": u"l",
        u"\u1d50": u"m", u"\u207f": u"n", u"\u1d52": u"o", u"\u1d56": u"p", u"\u02b3": u"r",
        u"\u02e2": u"s", u"\u1d57": u"t", u"\u1d58": u"u", u"\u1d5b": u"v", u"\u02b7": u"w",
        u"\u02e3": u"x", u"\u02b8": u"y", u"\u1dbb": u"z", u"\u2070": u"0", u"\u00b9": u"1",
        u"\u00b2": u"2", u"\u00b3": u"3", u"\u2074": u"4", u"\u2075": u"5", u"\u2076": u"6",
        u"\u2077": u"7", u"\u2078": u"8", u"\u2079": u"9", u"\u207a": u"+", u"\u207b": u"-",
        u"\u207c": u"=", u"\u207d": u"(", u"\u207e": u")", u"\u2080": u"0", u"\u2081": u"1",
        u"\u2082": u"2", u"\u2083": u"3", u"\u2084": u"4", u"\u2085": u"5", u"\u2086": u"6",
        u"\u2087": u"7", u"\u2088": u"8", u"\u2089": u"9", u"\u208a": u"+", u"\u208b": u"-",
        u"\u208c": u"=", u"\u208d": u"(", u"\u208e": u")", u"\u2090": u"a", u"\u2091": u"e",
        u"\u2092": u"o", u"\u2093": u"x", u"\u2095": u"h", u"\u2096": u"k", u"\u2097": u"l",
        u"\u2098": u"m", u"\u2099": u"n", u"\u209a": u"p", u"\u209b": u"s", u"\u209c": u"t",
        u"\u1d62": u"i", u"\u2c7c": u"j", u"\u1d63": u"r", u"\u1d64": u"u", u"\u1d65": u"v"
      }  # Map Unicode superscript/subscript modifier glyphs to plain ASCII equivalents.
      _normalized_text = u"".join(_super_sub_map.get(_char, _char) for _char in _clipboard_text)
      _start_pos, _end_pos = self._get_model_selection()
      self._model._push_undo(_start_pos)
      if _start_pos != _end_pos:
        _insert_para, _insert_offset = self._model._delete_range(*(_start_pos + _end_pos))
      else:
        _insert_para, _insert_offset = _start_pos
      _new_pos = self._model._insert_text(_insert_para, _insert_offset, _normalized_text, self._pending_style)
      self._pending_style = None
      self._pending_style_is_named = False
      self._sync_view_from_model(_new_pos, _new_pos)
    _result = None
    return _result

  def _on_select_all(self, _widget):
    # Select from the start of paragraph 0 to the end of the last paragraph.
    _last_index = len(self._model.paragraphs) - 1
    _last_len = self._model.paragraphs[_last_index]._length()
    self._sync_view_from_model((0, 0), (_last_index, _last_len))

  def _on_find_dialog(self, _widget):
    # Open or focus a modeless Find dialog with Close, Previous, and
    # Next buttons.  Reuses the existing window if one is already open
    # so repeated Ctrl+F presses do not stack duplicate dialogs.
    _existing = getattr(self, "_find_dialog", None)
    if _existing is not None:
      _existing.present()
      _entry = getattr(self, "_find_entry", None)
      if _entry is not None:
        _entry.grab_focus()
        _entry.select_region(0, -1)
    else:
      _dialog = Gtk.Dialog(title="Find", transient_for=self, modal=False)
      _dialog.set_destroy_with_parent(True)
      _dialog.set_resizable(False)
      _dialog.add_button("Close", Gtk.ResponseType.CLOSE)

      # Force button images visible so themes that hide dialog icons
      # still render directional arrows on Previous and Next.  Leave
      # Next without default focus until the user clicks it.
      _prev_button = _dialog.add_button("Previous", 1)
      _prev_button.set_image(Gtk.Image.new_from_icon_name("go-previous", Gtk.IconSize.BUTTON))
      _prev_button.set_always_show_image(True)
      _next_button = _dialog.add_button("Next", 2)
      _next_button.set_image(Gtk.Image.new_from_icon_name("go-next", Gtk.IconSize.BUTTON))
      _next_button.set_image_position(Gtk.PositionType.RIGHT)
      _next_button.set_always_show_image(True)
      _next_button.set_can_default(False)  # No default highlight on open.

      _content = _dialog.get_content_area()
      _content.set_spacing(6)
      _content.set_margin_top(10)
      _content.set_margin_bottom(10)
      _content.set_margin_start(10)
      _content.set_margin_end(10)

      _row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
      _label = Gtk.Label(label="Find:")
      _entry = Gtk.Entry()
      _entry.set_width_chars(28)
      _entry.set_text(self._last_search)
      _row.pack_start(_label, False, False, 0)
      _row.pack_start(_entry, True, True, 0)
      _content.pack_start(_row, False, False, 0)

      # Place Case sensitive below the entry and preserve its state
      # if the user closes and reopens the Find dialog.
      _case_check = Gtk.CheckButton(label="Case sensitive")
      _case_check.set_active(getattr(self, "_last_case_sensitive", False))
      _content.pack_start(_case_check, False, False, 0)

      def _on_response(_dlg, _response_id):
        # Keep the dialog open while stepping between matches; any
        # other response (Close button or window close) destroys it.
        _case_sensitive = _case_check.get_active()
        self._last_case_sensitive = _case_sensitive
        if _response_id == 1:
          self._find_step(_entry.get_text(), -1, _dlg, _case_sensitive)
        elif _response_id == 2:
          self._find_step(_entry.get_text(), 1, _dlg, _case_sensitive)
        else:
          _dlg.destroy()

      def _on_destroy(_dlg):
        # Clear cached widget references when the window closes.
        self._last_case_sensitive = _case_check.get_active()
        self._find_dialog = None
        self._find_entry = None

      _dialog.connect("response", _on_response)
      _dialog.connect("destroy", _on_destroy)
      self._find_dialog = _dialog
      self._find_entry = _entry
      _dialog.show_all()
      _entry.grab_focus()
      _entry.select_region(0, -1)

  def _on_font_dialog(self, _widget):
    #  Open the custom Font dialog and apply only character attributes modified by the user.
    _result = None  # Initialize single-exit return value.
    _current_style = self._active_style()  # Inspect active character style at cursor or selection start.
    _dialog = Gtk.Dialog(title="Font", parent=self, flags=Gtk.DialogFlags.MODAL)  # Create modal Font dialog.
    _dialog.set_default_size(520, -1)  # Match dialog width across Font, Paragraph, and Style dialogs.
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)  # Bind Enter key to confirm dialog changes.

    # Move Cancel and OK buttons into a custom right-aligned row so bottom margins match other dialogs.
    _cancel_button = _dialog.get_widget_for_response(Gtk.ResponseType.CANCEL)  # Retrieve generated Cancel button.
    _ok_button = _dialog.get_widget_for_response(Gtk.ResponseType.OK)  # Retrieve generated OK button.
    _action_area = _dialog.get_action_area()  # Fetch standard dialog action area container.
    _action_area.remove(_cancel_button)  # Detach Cancel from theme-padded action area.
    _action_area.remove(_ok_button)  # Detach OK from theme-padded action area.
    _action_area.set_no_show_all(True)  # Prevent empty action area from adding extra bottom padding.
    _action_area.hide()

    _button_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)  # Build custom action button row.
    _button_row.set_halign(Gtk.Align.END)  # Align Cancel and OK buttons flush right.
    _cancel_button.set_size_request(92, -1)  # Give Cancel and OK identical 92-pixel widths.
    _ok_button.set_size_request(92, -1)
    _button_row.pack_start(_cancel_button, False, False, 0)
    _button_row.pack_start(_ok_button, False, False, 0)

    _content = _dialog.get_content_area()  # Fetch dialog content area container.
    _content.set_spacing(12)  # Separate font controls from the bottom button row.
    _content.set_margin_top(10)
    _content.set_margin_bottom(12)
    _content.set_margin_start(14)
    _content.set_margin_end(14)

    _font_widgets = self._build_style_font_tab(None)  # Build shared Font tab widget layout.
    _content.pack_start(_font_widgets["container"], False, False, 0)

    # Populate font family, preserving any uninstalled foreign font name instead of defaulting to row 0.
    _initial_family = _current_style.font  # Record initial font family name for diff comparison.
    _target_font_lower = _initial_family.lower()  # Normalize font name for case-insensitive lookup.
    _font_combo = _font_widgets["font_combo"]  # Retrieve font family combo box widget.
    _font_model = _font_combo.get_model()  # Retrieve underlying list store of font families.
    _font_index = 0  # Track scan position in font family model.
    _font_found = False  # Flag when active font family is located in combo box.
    while _font_index < len(_font_model) and not _font_found:
      if _font_model[_font_index][0].lower() == _target_font_lower:
        _font_combo.set_active(_font_index)  # Select matching installed font family.
        _font_found = True
      _font_index += 1
    if not _font_found:
      _font_combo.prepend_text(_initial_family)  # Retain uninstalled foreign font (e.g. MS Sans Serif).
      _font_combo.set_active(0)

    # Capture initial character attributes so only user-modified settings overwrite mixed selections.
    _initial_size = round(float(_current_style.size), 1)  # Record initial point size.
    _initial_bold = bool(_current_style.bold)  # Record initial bold weight flag.
    _initial_italic = bool(_current_style.italic)  # Record initial italic slant flag.
    _initial_underline = bool(_current_style.underline)  # Record initial underline decoration flag.
    _initial_strike = bool(getattr(_current_style, "strike", False))  # Record initial strikethrough flag.
    _initial_script = getattr(_current_style, "script", "normal")  # Record initial script mode.
    _initial_hidden = bool(getattr(_current_style, "hidden", False))  # Record initial hidden text flag.
    _initial_rgba = _current_style.rgba  # Record initial foreground RGBA colour tuple or None.

    _font_widgets["size_spin"].set_value(_initial_size)  # Populate point size spinner.
    _font_widgets["size_spin"].set_activates_default(True)  # Allow Enter in size spinner to submit dialog.
    _font_widgets["bold_check"].set_active(_initial_bold)  # Sync Bold checkbox state.
    _font_widgets["italic_check"].set_active(_initial_italic)  # Sync Italic checkbox state.
    _font_widgets["underline_check"].set_active(_initial_underline)  # Sync Underline checkbox state.
    _font_widgets["strike_check"].set_active(_initial_strike)  # Sync Strikethrough checkbox state.
    _font_widgets["super_check"].set_active(_initial_script == "super")  # Sync Superscript checkbox state.
    _font_widgets["sub_check"].set_active(_initial_script == "sub")  # Sync Subscript checkbox state.
    _font_widgets["hidden_check"].set_active(_initial_hidden)  # Sync Hidden checkbox state.
    _font_widgets["color_btn"].set_style_rgba(_initial_rgba)  # Sync colour swatch button.

    _content.pack_start(_button_row, False, False, 0)  # Place action button row at bottom of dialog.
    _dialog.show_all()
    _ok_button.grab_default()  # Ensure OK remains the default Enter-key target after re-packing.

    if _dialog.run() == Gtk.ResponseType.OK:
      _changed_attrs = {}  # Collect only attributes whose values changed in the dialog.
      _chosen_family = _font_combo.get_active_text() or _initial_family  # Read selected font family.
      if _chosen_family != _initial_family:
        _changed_attrs["font"] = _chosen_family  # Record modified font family name.
      _chosen_size = round(float(_font_widgets["size_spin"].get_value()), 1)  # Read selected point size.
      if abs(_chosen_size - _initial_size) > 1e-6:
        _changed_attrs["size"] = _chosen_size  # Record modified point size.
      _chosen_bold = bool(_font_widgets["bold_check"].get_active())  # Read Bold checkbox state.
      if _chosen_bold != _initial_bold:
        _changed_attrs["bold"] = _chosen_bold  # Record modified bold state.
      _chosen_italic = bool(_font_widgets["italic_check"].get_active())  # Read Italic checkbox state.
      if _chosen_italic != _initial_italic:
        _changed_attrs["italic"] = _chosen_italic  # Record modified italic state.
      _chosen_underline = bool(_font_widgets["underline_check"].get_active())  # Read Underline checkbox state.
      if _chosen_underline != _initial_underline:
        _changed_attrs["underline"] = _chosen_underline  # Record modified underline state.
      _chosen_strike = bool(_font_widgets["strike_check"].get_active())  # Read Strikethrough checkbox state.
      if _chosen_strike != _initial_strike:
        _changed_attrs["strike"] = _chosen_strike  # Record modified strikethrough state.
      if _font_widgets["super_check"].get_active():
        _chosen_script = "super"  # Resolve Superscript mode when checked.
      elif _font_widgets["sub_check"].get_active():
        _chosen_script = "sub"  # Resolve Subscript mode when checked.
      else:
        _chosen_script = "normal"  # Revert to normal baseline when neither is checked.
      if _chosen_script != _initial_script:
        _changed_attrs["script"] = _chosen_script  # Record modified baseline script mode.
      _chosen_hidden = bool(_font_widgets["hidden_check"].get_active())  # Read Hidden checkbox state.
      if _chosen_hidden != _initial_hidden:
        _changed_attrs["hidden"] = _chosen_hidden  # Record modified hidden visibility state.
      _chosen_rgba = _font_widgets["color_btn"]._style_rgba  # Read chosen colour swatch RGBA tuple or None.
      if _chosen_rgba != _initial_rgba:
        _changed_attrs["rgba"] = _chosen_rgba  # Record modified foreground colour.

      if _changed_attrs:
        self._apply_selected_char_attrs(**_changed_attrs)  # Apply only modified properties across selection.
    _dialog.destroy()
    return _result

  def _on_list_dialog(self, _widget):
    # Configure list style and starting sequence number on the selected paragraphs.
    _start_pos, _end_pos = self._get_model_selection()  # Fetch active selection bounds.
    _paragraph_item = self._model.paragraphs[_start_pos[0]]  # Inspect first selected paragraph.

    # Find the head of the contiguous list block so Start At reflects and updates the block's first item.
    _block_head = _start_pos[0]
    if _paragraph_item.list_style not in ("none", "bullet"):
      while _block_head > 0 and self._model.paragraphs[_block_head - 1].list_style == _paragraph_item.list_style:
        _block_head -= 1
    _initial_start = max(1, int(self._model.paragraphs[_block_head].list_start))

    _dialog = Gtk.Dialog(title="Bullets and Numbering", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)
    _content = _dialog.get_content_area()
    _content.set_spacing(8)
    _content.set_margin_top(12)
    _content.set_margin_bottom(10)
    _content.set_margin_start(12)
    _content.set_margin_end(12)

    _row_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    _content.pack_start(_row_box, False, False, 0)

    _start_label = Gtk.Label(label="Start at:")
    _start_spin = Gtk.SpinButton.new_with_range(1, 9999, 1)
    _start_spin.set_value(_initial_start)
    _start_spin.set_activates_default(True)

    _style_label = Gtk.Label(label="Style:")
    _style_combo = self._build_list_style_combo()
    _toolbar_combo_width = self._list_combo.get_allocated_width()
    if _toolbar_combo_width > 1:
      _style_combo.set_size_request(_toolbar_combo_width, -1)
    _style_combo.set_tooltip_text("List Style")
    _style_model = _style_combo.get_model()
    _matched_index = 2
    for _index in range(len(_style_model)):
      if _style_model[_index][0] == _paragraph_item.list_style:
        _matched_index = _index
    _style_combo.set_active(_matched_index)

    _row_box.pack_start(_style_label, False, False, 0)
    _row_box.pack_start(_style_combo, False, False, 0)
    _row_box.pack_start(_start_label, False, False, 0)
    _row_box.pack_start(_start_spin, False, False, 0)

    _dialog.show_all()
    if _dialog.run() == Gtk.ResponseType.OK:
      _active_iter = _style_combo.get_active_iter()
      _chosen_code = _style_model.get_value(_active_iter, 0) if _active_iter is not None else "none"
      _start_num = max(1, _start_spin.get_value_as_int())
      _style_changed = any(
        self._model.paragraphs[_idx].list_style != _chosen_code
        for _idx in range(_start_pos[0], _end_pos[0] + 1)
      )  # Check whether any selected paragraph is changing its list_style.
      _start_changed = (_chosen_code not in ("none", "bullet") and _start_num != _initial_start)
      if _style_changed or _start_changed:
        self._model._push_undo(_start_pos)  # Snapshot model only when list style or start number changed.
        if _style_changed:
          self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_chosen_code)
        if _chosen_code not in ("none", "bullet"):
          _target_head = _start_pos[0]
          while _target_head > 0 and self._model.paragraphs[_target_head - 1].list_style == _chosen_code:
            _target_head -= 1
          self._model.paragraphs[_target_head].list_start = _start_num  # Preserve style_name when only Start at changed.
        self._model.modified = True
        self._sync_view_from_model(_start_pos, _end_pos)
    _dialog.destroy()
    _result = None
    return _result

  def _on_page_dialog(self, _widget):
    # Display the Page setup dialog to configure paper size, orientation, and margins in inches.
    (_start_para, _start_offset), (_end_para, _end_offset) = self._get_model_selection()

    _dialog = Gtk.Dialog(title="Page", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)
    _content = _dialog.get_content_area()
    _content.set_spacing(8)
    _content.set_margin_top(10)
    _content.set_margin_bottom(10)
    _content.set_margin_start(12)
    _content.set_margin_end(12)

    _paper_frame = Gtk.Frame(label="Paper")
    _paper_grid = Gtk.Grid()
    _paper_grid.set_row_spacing(6)
    _paper_grid.set_column_spacing(10)
    _paper_grid.set_margin_top(8)
    _paper_grid.set_margin_bottom(8)
    _paper_grid.set_margin_start(10)
    _paper_grid.set_margin_end(10)
    _paper_frame.add(_paper_grid)
    _content.pack_start(_paper_frame, False, False, 0)

    _paper_width_pt = float(self._model.paper_width) / 20.0
    _paper_height_pt = float(self._model.paper_height) / 20.0
    _is_landscape = _paper_width_pt > _paper_height_pt
    _base_width_pt = _paper_height_pt if _is_landscape else _paper_width_pt
    _base_height_pt = _paper_width_pt if _is_landscape else _paper_height_pt
    _current_paper = self._resolve_paper_size(_base_width_pt, _base_height_pt)

    _paper_sizes = Gtk.PaperSize.get_paper_sizes(False)
    if _current_paper.is_custom():
      _paper_sizes.insert(0, _current_paper)

    _size_combo = Gtk.ComboBoxText()
    _active_size_index = 0
    for _index, _candidate in enumerate(_paper_sizes):
      _size_combo.append_text(_candidate.get_display_name())
      if _candidate.get_name() == _current_paper.get_name():
        _active_size_index = _index
    _size_combo.set_active(_active_size_index)

    _orient_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
    _portrait_radio = Gtk.RadioButton.new_with_mnemonic_from_widget(None, "_Portrait")
    _landscape_radio = Gtk.RadioButton.new_with_mnemonic_from_widget(_portrait_radio, "_Landscape")
    if _is_landscape:
      _landscape_radio.set_active(True)
    else:
      _portrait_radio.set_active(True)
    _orient_box.pack_start(_portrait_radio, False, False, 0)
    _orient_box.pack_start(_landscape_radio, False, False, 0)

    _size_label = Gtk.Label(label="Size:")
    _size_label.set_halign(Gtk.Align.START)
    _orient_label = Gtk.Label(label="Orientation:")
    _orient_label.set_halign(Gtk.Align.START)
    _paper_grid.attach(_size_label, 0, 0, 1, 1)
    _paper_grid.attach(_size_combo, 1, 0, 1, 1)
    _paper_grid.attach(_orient_label, 0, 1, 1, 1)
    _paper_grid.attach(_orient_box, 1, 1, 1, 1)

    _margin_frame = Gtk.Frame(label="Margins (inches)")
    _margin_grid = Gtk.Grid()
    _margin_grid.set_row_spacing(6)
    _margin_grid.set_column_spacing(10)
    _margin_grid.set_margin_top(8)
    _margin_grid.set_margin_bottom(8)
    _margin_grid.set_margin_start(10)
    _margin_grid.set_margin_end(10)
    _margin_frame.add(_margin_grid)
    _content.pack_start(_margin_frame, False, False, 0)

    def _make_margin_spin(_twips_value):
      # Build a bounded margin spin button initialized from twips to inches.
      _adjustment = Gtk.Adjustment(
        value=round(float(_twips_value) / 1440.0, 2),
        lower=0.0, upper=4.0, step_increment=0.05, page_increment=0.25
      )
      _spin = Gtk.SpinButton(adjustment=_adjustment, climb_rate=0.05, digits=2)
      _spin.set_activates_default(True)
      _result = _spin
      return _result

    _left_spin = _make_margin_spin(self._model.margin_left)
    _right_spin = _make_margin_spin(self._model.margin_right)
    _top_spin = _make_margin_spin(self._model.margin_top)
    _bottom_spin = _make_margin_spin(self._model.margin_bottom)

    _margin_grid.attach(Gtk.Label(label="Left:", xalign=0.0), 0, 0, 1, 1)
    _margin_grid.attach(_left_spin, 1, 0, 1, 1)
    _margin_grid.attach(Gtk.Label(label="Right:", xalign=0.0), 2, 0, 1, 1)
    _margin_grid.attach(_right_spin, 3, 0, 1, 1)
    _margin_grid.attach(Gtk.Label(label="Top:", xalign=0.0), 0, 1, 1, 1)
    _margin_grid.attach(_top_spin, 1, 1, 1, 1)
    _margin_grid.attach(Gtk.Label(label="Bottom:", xalign=0.0), 2, 1, 1, 1)
    _margin_grid.attach(_bottom_spin, 3, 1, 1, 1)

    _dialog.show_all()
    if _dialog.run() == Gtk.ResponseType.OK:
      _chosen_index = max(0, _size_combo.get_active())
      _chosen_paper = _paper_sizes[_chosen_index]
      _chosen_width_pt = float(_chosen_paper.get_width(Gtk.Unit.POINTS))
      _chosen_height_pt = float(_chosen_paper.get_height(Gtk.Unit.POINTS))
      if _landscape_radio.get_active():
        _chosen_width_pt, _chosen_height_pt = _chosen_height_pt, _chosen_width_pt

      _new_width_twips = int(round(_chosen_width_pt * 20.0))
      _new_height_twips = int(round(_chosen_height_pt * 20.0))
      _new_left_twips = int(round(_left_spin.get_value() * 1440.0))
      _new_right_twips = int(round(_right_spin.get_value() * 1440.0))
      _new_top_twips = int(round(_top_spin.get_value() * 1440.0))
      _new_bottom_twips = int(round(_bottom_spin.get_value() * 1440.0))

      # Ensure left + right margins leave at least 1440 twips (1 inch) of printable width.
      if (_new_left_twips + _new_right_twips) >= (_new_width_twips - 1440):
        _new_left_twips = min(_new_left_twips, max(0, (_new_width_twips - 1440) // 2))
        _new_right_twips = min(_new_right_twips, max(0, (_new_width_twips - 1440) // 2))
      if (_new_top_twips + _new_bottom_twips) >= (_new_height_twips - 1440):
        _new_top_twips = min(_new_top_twips, max(0, (_new_height_twips - 1440) // 2))
        _new_bottom_twips = min(_new_bottom_twips, max(0, (_new_height_twips - 1440) // 2))

      if (
        _new_width_twips != self._model.paper_width
        or _new_height_twips != self._model.paper_height
        or _new_left_twips != self._model.margin_left
        or _new_right_twips != self._model.margin_right
        or _new_top_twips != self._model.margin_top
        or _new_bottom_twips != self._model.margin_bottom
      ):
        self._model._push_undo((_start_para, _start_offset))
        self._model.paper_width = _new_width_twips
        self._model.paper_height = _new_height_twips
        self._model.margin_left = _new_left_twips
        self._model.margin_right = _new_right_twips
        self._model.margin_top = _new_top_twips
        self._model.margin_bottom = _new_bottom_twips
        self._model.modified = True
        self._sync_view_from_model((_end_para, _end_offset), (_start_para, _start_offset))

    _dialog.destroy()
    _result = None
    return _result

  def _on_paragraph_dialog(self, _widget):
    # Display the Paragraph formatting dialog with Keep with next, Page break before, and Cancel/OK buttons.
    (_start_para, _start_offset), (_end_para, _end_offset) = self._get_model_selection()  # Fetch selection bounds.
    _first_para = self._model.paragraphs[_start_para]  # Read initial values from first selected paragraph.
    _dialog = Gtk.Dialog(title="Paragraph", parent=self, flags=Gtk.DialogFlags.MODAL)  # Create modal dialog.
    _dialog.set_default_size(520, -1)  # Match dialog width across Font, Paragraph, and List dialogs.
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _dialog.set_default_response(Gtk.ResponseType.OK)  # Bind Enter key to confirm dialog changes.

    _cancel_button = _dialog.get_widget_for_response(Gtk.ResponseType.CANCEL)  # Retrieve generated Cancel button.
    _ok_button = _dialog.get_widget_for_response(Gtk.ResponseType.OK)  # Retrieve generated OK button.
    _action_area = _dialog.get_action_area()  # Fetch standard dialog action area container.
    _action_area.remove(_cancel_button)  # Detach Cancel from theme-padded action area.
    _action_area.remove(_ok_button)  # Detach OK from theme-padded action area.
    _action_area.set_no_show_all(True)  # Prevent empty action area from adding bottom padding.
    _action_area.hide()

    _button_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)  # Build custom right-aligned button row.
    _button_row.set_halign(Gtk.Align.END)  # Align right edge of OK flush with right-hand controls.
    _cancel_button.set_size_request(92, -1)  # Give Cancel and OK identical 92-pixel widths.
    _ok_button.set_size_request(92, -1)
    _button_row.pack_start(_cancel_button, False, False, 0)
    _button_row.pack_start(_ok_button, False, False, 0)

    _content = _dialog.get_content_area()
    _content.set_spacing(14)  # Separate formatting grid from bottom button row.
    _content.set_margin_top(12)
    _content.set_margin_bottom(12)
    _content.set_margin_start(14)
    _content.set_margin_end(14)

    _grid = Gtk.Grid()  # Arrange Indentation (left) and Spacing + Pagination flags (right) in a 6-row grid.
    _grid.set_row_spacing(6)
    _grid.set_column_spacing(10)
    _grid.set_hexpand(True)
    _content.pack_start(_grid, False, False, 0)  # Prevent vertical expansion padding around the grid.

    _indent_hdr = Gtk.Label(xalign=0.0)
    _indent_hdr.set_markup("<b>Indentation (inches)</b>")  # Left column section heading.
    _spacing_hdr = Gtk.Label(xalign=0.0)
    _spacing_hdr.set_markup("<b>Spacing (points)</b>")  # Right column section heading.

    _grid.attach(_indent_hdr, 0, 0, 2, 1)
    _grid.attach(_spacing_hdr, 3, 0, 2, 1)

    _col_spacer = Gtk.Box()  # Flexible horizontal spacer pushing Spacing controls above Cancel/OK buttons.
    _col_spacer.set_hexpand(True)
    _grid.attach(_col_spacer, 2, 0, 1, 6)

    _has_list = any(self._model.paragraphs[_idx].list_style != "none" for _idx in range(_start_para, _end_para + 1))  # Allow -0.50 in left indent when selection contains a list item.
    _min_left_in = -0.50 if _has_list else 0.0  # Clamp minimum left indent in inches.

    _init_left_in = round(float(_first_para.left_indent) / 1440.0, 2)  # Convert initial left indent to inches.
    _left_adj = Gtk.Adjustment(value=_init_left_in, lower=_min_left_in, upper=5.0, step_increment=0.05, page_increment=0.25)
    _left_spin = Gtk.SpinButton(adjustment=_left_adj, climb_rate=0.05, digits=2)  # Create left indent spinner.
    _left_spin.set_activates_default(True)

    _init_first_in = round(float(_first_para.first_indent) / 1440.0, 2)  # Convert initial first-line indent to inches.
    _first_adj = Gtk.Adjustment(value=_init_first_in, lower=-5.0, upper=5.0, step_increment=0.05, page_increment=0.25)
    _first_spin = Gtk.SpinButton(adjustment=_first_adj, climb_rate=0.05, digits=2)  # Create first-line indent spinner.
    _first_spin.set_activates_default(True)

    _align_combo = Gtk.ComboBoxText()  # Dropdown for paragraph alignment (British spelling "Centre").
    _align_items = [("left", "Left"), ("center", "Centre"), ("right", "Right"), ("justify", "Justified")]
    _init_align = _first_para.align  # Record initial alignment code from first selected paragraph.
    _active_align_index = 0
    for _idx, (_code, _text) in enumerate(_align_items):
      _align_combo.append(_code, _text)  # Populate alignment dropdown option.
      if _code == _init_align:
        _active_align_index = _idx  # Select option matching initial paragraph alignment.
    _align_combo.set_active(_active_align_index)
    _left_label = Gtk.Label(label="Left:", xalign=0.0)
    _first_label = Gtk.Label(label="First line:", xalign=0.0)
    _align_label = Gtk.Label(label="Alignment:", xalign=0.0)
    _left_label.set_size_request(108, -1)  # Fix left-column label width to 108 pixels.
    _first_label.set_size_request(108, -1)
    _align_label.set_size_request(108, -1)

    _grid.attach(_left_label, 0, 1, 1, 1)
    _grid.attach(_left_spin, 1, 1, 1, 1)
    _grid.attach(_first_label, 0, 2, 1, 1)
    _grid.attach(_first_spin, 1, 2, 1, 1)
    _grid.attach(_align_label, 0, 3, 1, 1)
    _grid.attach(_align_combo, 1, 3, 1, 1)

    _init_before_pt = int(round(float(getattr(_first_para, "space_before", 0)) / 20.0))  # Convert space-before to pt.
    _before_adj = Gtk.Adjustment(value=_init_before_pt, lower=0, upper=144, step_increment=1, page_increment=6)
    _before_spin = Gtk.SpinButton(adjustment=_before_adj, climb_rate=1.0, digits=0)  # Create space-before spinner.
    _before_spin.set_activates_default(True)

    _init_after_pt = int(round(float(getattr(_first_para, "space_after", 0)) / 20.0))  # Convert space-after to pt.
    _after_adj = Gtk.Adjustment(value=_init_after_pt, lower=0, upper=144, step_increment=1, page_increment=6)
    _after_spin = Gtk.SpinButton(adjustment=_after_adj, climb_rate=1.0, digits=0)  # Create space-after spinner.
    _after_spin.set_activates_default(True)

    _line_combo = Gtk.ComboBoxText()  # Dropdown for standard RTF multiple line spacing presets.
    _init_line_sp = max(240, int(getattr(_first_para, "line_spacing", 240)))  # Read initial line spacing in 240ths.
    _line_items = [("240", "1.0"), ("276", "1.15"), ("360", "1.5"), ("480", "2.0")]
    if format(_init_line_sp, "d") not in ("240", "276", "360", "480"):
      _line_items.append((format(_init_line_sp, "d"), format(round(_init_line_sp / 240.0, 2), "g") + "x"))
    _active_line_idx = 0

    for _idx, (_code, _label) in enumerate(_line_items):
      _line_combo.append(_code, _label)  # Populate line spacing dropdown option.
      if int(_code) == _init_line_sp:
        _active_line_idx = _idx  # Select option matching initial paragraph line spacing.
    _line_combo.set_active(_active_line_idx)

    _init_keep_next = bool(getattr(_first_para, "keep_next", False))  # Read initial keep-with-next flag (\keepn).
    _keep_next_check = Gtk.CheckButton.new_with_label("Keep with next")  # Keep paragraph on same page as next.
    _keep_next_check.set_active(_init_keep_next)

    _init_page_break = bool(getattr(_first_para, "page_break_before", False))  # Read initial page-break flag (\pagebb).
    _page_break_check = Gtk.CheckButton.new_with_label("Page break before")  # Start paragraph on a new page.
    _page_break_check.set_active(_init_page_break)

    _before_label = Gtk.Label(label="Before:", xalign=0.0)
    _after_label = Gtk.Label(label="After:", xalign=0.0)
    _line_label = Gtk.Label(label="Line spacing:", xalign=0.0)
    _before_label.set_size_request(108, -1)  # Fix right-column label width to 108 pixels.
    _after_label.set_size_request(108, -1)
    _line_label.set_size_request(108, -1)

    _grid.attach(_before_label, 3, 1, 1, 1)
    _grid.attach(_before_spin, 4, 1, 1, 1)
    _grid.attach(_after_label, 3, 2, 1, 1)
    _grid.attach(_after_spin, 4, 2, 1, 1)
    _grid.attach(_line_label, 3, 3, 1, 1)
    _grid.attach(_line_combo, 4, 3, 1, 1)
    _grid.attach(_keep_next_check, 3, 4, 2, 1)  # Place Keep with next directly below Line spacing.
    _grid.attach(_page_break_check, 3, 5, 2, 1)  # Place Page break before directly below Keep with next.

    _ctrl_group = Gtk.SizeGroup(mode=Gtk.SizeGroupMode.HORIZONTAL)  # Give all spin buttons and drop downs equal width.
    for _ctrl in (_left_spin, _first_spin, _align_combo, _before_spin, _after_spin, _line_combo):
      _ctrl_group.add_widget(_ctrl)

    _content.pack_start(_button_row, False, False, 0)  # Place custom button row below formatting controls.
    _dialog.show_all()
    _ok_button.grab_default()  # Ensure OK remains the default Enter-key target after re-packing.

    if _dialog.run() == Gtk.ResponseType.OK:
      _new_left_in = round(_left_spin.get_value(), 2)  # Read rounded left indent value from spinner.
      _new_first_in = round(_first_spin.get_value(), 2)  # Read rounded first-line indent value from spinner.
      _new_before_pt = int(round(_before_spin.get_value()))  # Read integer space-before points from spinner.
      _new_after_pt = int(round(_after_spin.get_value()))  # Read integer space-after points from spinner.
      _new_line_sp = int(_line_combo.get_active_id() or format(_init_line_sp, "d"))  # Read chosen line spacing code.
      _new_align = _align_combo.get_active_id() or _init_align  # Read chosen alignment code.
      _new_keep_next = bool(_keep_next_check.get_active())  # Read chosen keep-with-next checkbox state.
      _new_page_break = bool(_page_break_check.get_active())  # Read chosen page-break-before checkbox state.

      _apply_left = int(round(_new_left_in * 1440.0)) if abs(_new_left_in - _init_left_in) > 1e-6 else None  # Delta only.
      _apply_first = int(round(_new_first_in * 1440.0)) if abs(_new_first_in - _init_first_in) > 1e-6 else None  # Delta.
      _apply_before = (_new_before_pt * 20) if _new_before_pt != _init_before_pt else None  # Delta in twips.
      _apply_after = (_new_after_pt * 20) if _new_after_pt != _init_after_pt else None  # Delta in twips.
      _apply_line = _new_line_sp if _new_line_sp != _init_line_sp else None  # Apply line spacing only if changed.
      _apply_align = _new_align if _new_align != _init_align else None  # Leave alignment untouched if unchanged.
      _apply_keep_next = _new_keep_next if _new_keep_next != _init_keep_next else None  # Apply keep_next only if changed.
      _apply_page_break = _new_page_break if _new_page_break != _init_page_break else None  # Apply page_break_before.

      if any(
        _v is not None for _v in (
          _apply_left, _apply_first, _apply_before, _apply_after,
          _apply_line, _apply_align, _apply_keep_next, _apply_page_break
        )
      ):
        self._model._push_undo((_start_para, _start_offset))  # Snapshot model only when at least one setting changed.
        self._model._apply_paragraph_style(
          _start_para, _end_para,
          _align=_apply_align, _left_indent=_apply_left, _first_indent=_apply_first,
          _space_before=_apply_before, _space_after=_apply_after, _line_spacing=_apply_line,
          _keep_next=_apply_keep_next, _page_break_before=_apply_page_break
        )  # Apply only modified paragraph attributes across selection.
        self._sync_view_from_model((_end_para, _end_offset), (_start_para, _start_offset))  # Re-render updated view.

    _dialog.destroy()
    _result = None
    return _result

  def _on_print(self, _widget):
    #  Paginate and print the styled document model with editable embedded page setup.
    _result = None  # Initialize single-exit return value.
    _operation = Gtk.PrintOperation()  # Instantiate GTK print operation controller.
    _operation.set_embed_page_setup(True)  # Embed page setup tab directly inside print dialog.
    _page_setup = Gtk.PageSetup()  # Create initial page setup matching model paper geometry.
    _paper_width_pt = float(self._model.paper_width) / 20.0  # Convert paper width from twips to points.
    _paper_height_pt = float(self._model.paper_height) / 20.0  # Convert paper height from twips to points.
    _is_landscape = _paper_width_pt > _paper_height_pt  # Detect landscape orientation when width exceeds height.
    _base_width_pt = _paper_height_pt if _is_landscape else _paper_width_pt  # Normalize portrait width in points.
    _base_height_pt = _paper_width_pt if _is_landscape else _paper_height_pt  # Normalize portrait height in points.
    _paper_size = self._resolve_paper_size(_base_width_pt, _base_height_pt)  # Match or build Gtk.PaperSize.
    _page_setup.set_paper_size(_paper_size)
    _page_setup.set_orientation(
      Gtk.PageOrientation.LANDSCAPE if _is_landscape else Gtk.PageOrientation.PORTRAIT
    )  # Apply portrait or landscape orientation to page setup.
    _page_setup.set_left_margin(0.0, Gtk.Unit.POINTS)  # Zero GTK print margins so model margins control exact placement.
    _page_setup.set_right_margin(0.0, Gtk.Unit.POINTS)
    _page_setup.set_top_margin(0.0, Gtk.Unit.POINTS)
    _page_setup.set_bottom_margin(0.0, Gtk.Unit.POINTS)
    _operation.set_default_page_setup(_page_setup)
    _pages = []  # Store paginated lists of (Pango.Layout, left_pt, top_pt) tuples per page.
    _chosen_dimensions = [None]  # Capture final sheet dimensions chosen in Print Setup.

    def _escape_markup(_text):
      #  Strip invalid XML control characters and escape XML entities for Pango markup.
      _clean_characters = []  # Accumulate XML-safe Unicode characters.
      for _character in _text:
        _code_point = ord(_character)  # Inspect Unicode scalar value.
        if _code_point >= 32 or _character in (u"\t", u"\n"):
          _clean_characters.append(_character)  # Keep printable characters, tabs, and newlines.
      _clean_text = u"".join(_clean_characters)  # Join sanitized characters into clean string.
      _escaped_text = (
        _clean_text.replace(u"&", u"&amp;")
        .replace(u"<", u"&lt;")
        .replace(u">", u"&gt;")
        .replace(u'"', u"&quot;")
        .replace(u"'", u"&apos;")
      )  # Escape standard XML special characters for Pango.Layout.set_markup.
      _escaped_result = _escaped_text  # Assign escaped text to single-exit variable.
      return _escaped_result

    def _build_run_markup(_run, _text, _allow_underline=True):
      #  Wrap a text segment in a Pango span tag matching the run's style attributes.
      if getattr(_run, "hidden", False):
        _markup_result = u""  # Omit hidden text (\v) from printed and previewed pages.
      else:
        _use_underline = _run.underline and _allow_underline  # Suppress underline on list markers.
        _script_mode = getattr(_run, "script", "normal")  # Read baseline script mode (normal, sub, or super).
        if _script_mode == "super":
          _effective_size = max(1.0, _run.size * 0.68)  # Scale superscript font size to 68%.
          _rise_pango = int(round(0.42 * _run.size * Pango.SCALE))  # Raise superscript baseline.
        elif _script_mode == "sub":
          _effective_size = max(1.0, _run.size * 0.68)  # Scale subscript font size to 68%.
          _rise_pango = int(round(-0.22 * _run.size * Pango.SCALE))  # Lower subscript baseline.
        else:
          _effective_size = _run.size  # Use unscaled font point size.
          _rise_pango = 0  # Keep normal baseline offset.
        _attributes = [
          u'font_family="' + _escape_markup(_run.font) + u'"',
          u'size="' + format(int(round(_effective_size * Pango.SCALE)), "d") + u'"',
          u'rise="' + format(_rise_pango, "d") + u'"',
          u'weight="' + (u"bold" if _run.bold else u"normal") + u'"',
          u'style="' + (u"italic" if _run.italic else u"normal") + u'"',
          u'underline="' + (u"single" if _use_underline else u"none") + u'"',
          u'strikethrough="' + (u"true" if getattr(_run, "strike", False) else u"false") + u'"'
        ]  # Assemble Pango span attributes matching _text_run properties.
        if _run.rgba is not None:
          _red_hex = format(int(round(_run.rgba[0] * 255)), "02x")  # Format red channel hex byte.
          _green_hex = format(int(round(_run.rgba[1] * 255)), "02x")  # Format green channel hex byte.
          _blue_hex = format(int(round(_run.rgba[2] * 255)), "02x")  # Format blue channel hex byte.
          _attributes.append(u'foreground="#' + _red_hex + _green_hex + _blue_hex + u'"')
        _markup_result = u"<span " + u" ".join(_attributes) + u">" + _escape_markup(_text) + u"</span>"
      return _markup_result

    def _create_paragraph_entries(_context, _paragraph_index, _content_width):
      #  Measure Pango layouts using Gtk.TextView's exact 96-DPI context, marker prefix, and _build_tabs array.
      _entry_result = None  # Initialize single-exit return value.
      _paragraph_item = self._model.paragraphs[_paragraph_index]  # Fetch target paragraph from document model.
      _marker_raw = self._model._format_list_marker(_paragraph_index)  # Build bullet or sequence marker with tab.
      _marker_label = _marker_raw.rstrip(u"\t")  # Extract visible bullet or numeral without trailing tab.
      _is_list = (_paragraph_item.list_style != "none" and len(_marker_label) > 0)  # True for active list items.
      _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to 96-DPI screen pixels.
      _pt_per_px = 72.0 / 96.0  # Scale factor from 96-DPI screen pixels to 72-DPI print points.
      _hanging_px = int(round(360.0 * _pixels_per_twip))  # Standard 0.25-inch (24 px) hanging list marker offset.

      # Compute exact 96-DPI pixel wrap width and margins matching _sync_view_from_model.
      _sheet_width_px = max(200, int(round(self._model.paper_width * _pixels_per_twip)))  # Sheet width in pixels.
      _left_margin_px = max(0, int(round(self._model.margin_left * _pixels_per_twip)))  # Printable left margin in px.
      _right_margin_px = max(0, int(round(self._model.margin_right * _pixels_per_twip)))  # Printable right margin.
      _list_left_twips = 720 if _is_list else 0  # Lists reserve 0.5 inches (720 twips) for the marker column.
      _base_left_px = int(round((_list_left_twips + _paragraph_item.left_indent) * _pixels_per_twip))  # Body X in px.
      _right_indent_px = int(round(max(0, getattr(_paragraph_item, "right_indent", 0)) * _pixels_per_twip))  # Right indent.
      _usable_width_px = max(
        1, _sheet_width_px - (_left_margin_px + _base_left_px) - (_right_margin_px + _right_indent_px)
      )  # Exact wrap width in 96-DPI pixels matching Gtk.TextView.

      _left_margin_points = float(_left_margin_px) * _pt_per_px  # Printable left margin in 72-DPI points.
      _base_left_points = max(0.0, _left_margin_points + (float(_base_left_px) * _pt_per_px))  # Body X in 72-DPI pt.
      _user_first_px = int(round(float(_paragraph_item.first_indent) * _pixels_per_twip))  # Signed first-line indent.
      _line1_indent_px = (-_hanging_px + _user_first_px) if _is_list else _user_first_px  # Match Gtk.TextView indent.

      # Build styled marker markup and measure its exact pixel width for _build_tabs when _is_list is True.
      _marker_width_px = 0  # Track rendered pixel width of visible bullet or numeral.
      _markup_chunks = []  # Collect Pango span markup strings across marker and body runs.
      if _is_list:
        _explicit_marker = getattr(_paragraph_item, "list_marker_style", None)  # Fetch optional explicit marker style.
        if _explicit_marker is not None:
          _base_marker_run = _explicit_marker  # Prefer explicit marker formatting stored on the paragraph.
        elif _paragraph_item.runs:
          _base_marker_run = _paragraph_item.runs[0]  # Fall back to first text run's font and size.
        else:
          _base_marker_run = self._model._style_at(_paragraph_index, 0)  # Fall back to active style on empty lines.
        _marker_run = _base_marker_run._clone(_base_marker_run.text)  # Clone style before clearing text decorations.
        _marker_run.underline = False  # Never underline list markers.
        _marker_run.strike = False  # Never strike through list markers.
        _marker_run.hidden = False  # Keep list markers visible.
        _marker_run.script = "normal"  # Keep list markers on normal baseline.

        _measure_layout = self._textview.create_pango_layout("")  # Measure visible marker width at 96 DPI.
        _measure_layout.set_markup(_build_run_markup(_marker_run, _marker_label, False))  # Format marker glyph only.
        _, _marker_logical = _measure_layout.get_extents()  # Query logical bounding box in Pango units.
        _marker_width_px = int(round(float(_marker_logical.width) / float(Pango.SCALE)))  # Convert width to pixels.
        _markup_chunks.append(_build_run_markup(_marker_run, _marker_raw, False))  # Prepend marker + tab to layout.

      # Configure paragraph layout at 96 DPI using the shared _build_tabs method so stops match Gtk.TextView.
      _layout = self._textview.create_pango_layout("")  # Use editor 96-DPI context so line wraps match 100%.
      _layout.set_wrap(Pango.WrapMode.WORD_CHAR)  # Match Gtk.TextView word-then-character wrapping.
      _layout.set_width(_usable_width_px * Pango.SCALE)  # Set exact 96-DPI pixel wrap width.

      _base_pt = (
        max([_run.size for _run in _paragraph_item.runs])
        if _paragraph_item.runs
        else float(self._model.default_size)
      )  # Determine tallest font size in points for line leading calculation.
      _line_mult = max(1.0, float(getattr(_paragraph_item, "line_spacing", 240)) / 240.0)  # Line spacing factor.
      _extra_leading_px = int(round((_line_mult - 1.0) * _base_pt * (96.0 / 72.0)))  # Extra inter-line pixels.
      _layout.set_spacing(max(0, _extra_leading_px) * Pango.SCALE)  # Apply inter-line spacing in Pango units.

      _alignment_map = {
        "left": Pango.Alignment.LEFT,  # Map left justification to Pango.Alignment.LEFT.
        "center": Pango.Alignment.CENTER,  # Map center justification to Pango.Alignment.CENTER.
        "right": Pango.Alignment.RIGHT,  # Map right justification to Pango.Alignment.RIGHT.
        "justify": Pango.Alignment.LEFT  # Use left alignment paired with set_justify(True) for full justification.
      }
      _layout.set_alignment(_alignment_map.get(_paragraph_item.align, Pango.Alignment.LEFT))  # Set alignment.
      _layout.set_justify(_paragraph_item.align == "justify")  # Enable full justification when requested.
      if _line1_indent_px != 0:
        _layout.set_indent(_line1_indent_px * Pango.SCALE)  # Apply hanging list or first-line indent in Pango units.
      _layout.set_tabs(self._build_tabs(_paragraph_item, _is_list, 96.0, _marker_width_px))  # Reuse shared tab builder.

      # Append body text runs (or zero-width space on empty non-list lines to preserve line height).
      if _paragraph_item.runs:
        for _run in _paragraph_item.runs:
          if len(_run.text) > 0:
            _markup_chunks.append(_build_run_markup(_run, _run.text, True))  # Format non-empty run span.
      if not _markup_chunks:
        _empty_run = self._model._style_at(_paragraph_index, 0)  # Resolve active style for empty line height.
        _markup_chunks.append(_build_run_markup(_empty_run, u"\u200b", False))  # Preserve empty line height.
      _layout.set_markup(u"".join(_markup_chunks))  # Set combined Pango markup on paragraph layout.

      _entries = [(_layout, _base_left_points)]  # Single unified layout per paragraph matching Gtk.TextView.
      _entry_result = (_layout, _entries)  # Package body layout and drawing entries tuple.
      return _entry_result

    def _begin_print(_print_operation, _context):
      #  Pre-measure every visible paragraph layout and paginate in 72-DPI points honoring \pagebb and \keepn.
      _begin_result = None  # Initialize single-exit return value.
      del _pages[:]  # Clear any prior paginated page entries.
      _active_setup = _context.get_page_setup()  # Inspect active print page setup.
      _physical_width_pt = float(_context.get_width())  # Read printable width reported by context.
      _physical_height_pt = float(_context.get_height())  # Read printable height reported by context.
      if _active_setup is not None:
        # Add page setup margins back so _physical_width_pt and _physical_height_pt reflect full sheet size.
        _physical_width_pt += (
          float(_active_setup.get_left_margin(Gtk.Unit.POINTS))
          + float(_active_setup.get_right_margin(Gtk.Unit.POINTS))
        )
        _physical_height_pt += (
          float(_active_setup.get_top_margin(Gtk.Unit.POINTS))
          + float(_active_setup.get_bottom_margin(Gtk.Unit.POINTS))
        )
      _chosen_dimensions[0] = (_physical_width_pt, _physical_height_pt)  # Store full sheet dimensions in points.
      _new_width_twips = int(round(_physical_width_pt * 20.0))  # Convert sheet width to twips.
      _new_height_twips = int(round(_physical_height_pt * 20.0))  # Convert sheet height to twips.
      if _new_width_twips != self._model.paper_width or _new_height_twips != self._model.paper_height:
        # Sync updated paper dimensions from Print Setup back into the document model.
        _sel_start, _sel_end = self._get_model_selection()  # Capture current selection bounds.
        self._model._push_undo(_sel_start)  # Snapshot document before updating paper dimensions.
        self._model.paper_width = _new_width_twips
        self._model.paper_height = _new_height_twips
        self._model.modified = True
        self._sync_view_from_model(_sel_start, _sel_end)  # Re-wrap editor view to match chosen paper size.

      _margin_left_pt = float(self._model.margin_left) / 20.0  # Left margin in 72-DPI points.
      _margin_right_pt = float(self._model.margin_right) / 20.0  # Right margin in 72-DPI points.
      _margin_top_pt = float(self._model.margin_top) / 20.0  # Top margin in 72-DPI points.
      _margin_bottom_pt = float(self._model.margin_bottom) / 20.0  # Bottom margin in 72-DPI points.
      _content_width = max(1.0, _physical_width_pt - _margin_left_pt - _margin_right_pt)  # Printable width in pt.
      _content_height = max(1.0, _physical_height_pt - _margin_top_pt - _margin_bottom_pt)  # Printable height in pt.

      # Measure each visible paragraph's 96-DPI Pango layout and omit fully hidden paragraphs.
      _pt_per_px = 72.0 / 96.0  # Convert 96-DPI pixel height to 72-DPI points.
      _measured = []  # Collect measured visible paragraph metrics.
      for _paragraph_index in range(len(self._model.paragraphs)):
        _para_item = self._model.paragraphs[_paragraph_index]  # Fetch paragraph from model.
        _all_runs_hidden = (
          len(_para_item.runs) > 0
          and all(getattr(_run, "hidden", False) for _run in _para_item.runs)
        )  # Skip paragraphs whose text runs are 100% hidden (\v).
        if not _all_runs_hidden:
          _space_before_pt = max(0.0, float(getattr(_para_item, "space_before", 0)) / 20.0)  # Space before in pt.
          _space_after_pt = max(0.0, float(getattr(_para_item, "space_after", 0)) / 20.0)  # Space after in pt.
          _body_layout, _entries = _create_paragraph_entries(_context, _paragraph_index, _content_width)
          _, _logical_rectangle = _body_layout.get_extents()  # Query logical paragraph bounding box.
          _paragraph_height = (float(_logical_rectangle.height) / float(Pango.SCALE)) * _pt_per_px  # Height in pt.
          _measured.append((_para_item, _space_before_pt, _paragraph_height, _space_after_pt, _entries))

      # Flow measured paragraphs across pages while keeping \keepn chains together.
      _current_page = []  # Accumulate (layout, left_pt, top_pt) entries for current page.
      _cursor_vertical = _margin_top_pt  # Track vertical cursor position on active page.
      _para_count = len(_measured)  # Count visible measured paragraphs.
      for _paragraph_index in range(_para_count):
        _para_item, _space_before_pt, _paragraph_height, _space_after_pt, _entries = _measured[_paragraph_index]
        if _current_page and bool(getattr(_para_item, "page_break_before", False)):
          _pages.append(_current_page)  # Start a fresh page when \pagebb is set on the paragraph.
          _current_page = []
          _cursor_vertical = _margin_top_pt
        _effective_before_pt = _space_before_pt if _current_page else 0.0  # Suppress space_before at top of page.
        _required_height = _effective_before_pt + _paragraph_height  # Minimum height required on current page.
        if bool(getattr(_para_item, "keep_next", False)) and (_paragraph_index + 1) < _para_count:
          _chain_index = _paragraph_index + 1
          _chain_done = False
          while _chain_index < _para_count and not _chain_done:
            _next_item, _next_before, _next_height, _, _ = _measured[_chain_index]
            if _chain_index > (_paragraph_index + 1) and bool(getattr(_next_item, "page_break_before", False)):
              _chain_done = True  # Stop chain before a subsequent explicit page break.
            else:
              _required_height += _measured[_chain_index - 1][3] + _next_before + _next_height
              if not bool(getattr(_next_item, "keep_next", False)) or _required_height >= _content_height:
                _chain_done = True
              _chain_index += 1
          _required_height = min(_required_height, _content_height)
        if _current_page and (_cursor_vertical + _required_height) > (_margin_top_pt + _content_height):
          _pages.append(_current_page)  # Break page when paragraph or keep-next chain overflows.
          _current_page = []
          _cursor_vertical = _margin_top_pt
          _effective_before_pt = 0.0
        _cursor_vertical += _effective_before_pt
        for _entry_layout, _entry_left in _entries:
          _current_page.append((_entry_layout, _entry_left, _cursor_vertical))
        _cursor_vertical += _paragraph_height + _space_after_pt

      if _current_page:
        _pages.append(_current_page)
      if not _pages:
        _pages.append([])
      _print_operation.set_n_pages(len(_pages))
      return _begin_result

    def _render_page_to_cairo(_cairo_context, _page_number):
      #  Paint all 96-DPI Pango layouts for _page_number scaled to 72-DPI page coordinates.
      _render_result = None  # Initialize single-exit return value.
      if 0 <= _page_number < len(_pages):
        _pt_per_px = 72.0 / 96.0  # Convert 96-DPI Pango layout coordinates to 72-DPI print points.
        for _layout, _position_horizontal, _position_vertical in _pages[_page_number]:
          _cairo_context.save()
          _cairo_context.move_to(_position_horizontal, _position_vertical)
          _cairo_context.scale(_pt_per_px, _pt_per_px)
          PangoCairo.update_layout(_cairo_context, _layout)
          PangoCairo.show_layout(_cairo_context, _layout)
          _cairo_context.restore()
      return _render_result

    def _draw_page(_print_operation, _context, _page_number):
      #  Render the requested print page onto Gtk.PrintContext's Cairo context.
      _draw_result = None  # Initialize single-exit return value.
      _render_page_to_cairo(_context.get_cairo_context(), _page_number)
      return _draw_result

    def _on_preview(_print_operation, _preview_context, _context, _parent_window):
      #  Display built-in Print Preview matching the standard desktop preview toolbar and editor backdrop.
      _result = None  # Initialize single-exit return value.
      _base_scale = 96.0 / 72.0  # Base 100% scale converting 72-DPI points to 96-DPI screen pixels.
      _recording_surface = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)  # Off-screen Cairo surface.
      _recording_context = cairo.Context(_recording_surface)  # Cairo context used to paginate layouts.
      _font_options = cairo.FontOptions()  # Configure crisp font metrics hinting matching editor view.
      _font_options.set_hint_metrics(cairo.HINT_METRICS_ON)
      _recording_context.set_font_options(_font_options)
      _context.set_cairo_context(_recording_context, 72.0, 72.0)  # Attach 72-DPI Cairo context to print context.
      _begin_print(_print_operation, _context)  # Paginate document pages before building preview window.

      _sheet_width_pt = _chosen_dimensions[0][0] if _chosen_dimensions[0] is not None else float(_context.get_width())
      _sheet_height_pt = _chosen_dimensions[0][1] if _chosen_dimensions[0] is not None else float(_context.get_height())
      _preview_state = {"page": 0, "zoom": 1.0, "zoom_mode": "100", "syncing_ui": False}  # Track active page, zoom multiplier, highlighted zoom mode ("fit_page", "fit_width", "100", "custom"), and guard.
      _preview_closed = [False]  # Guard against duplicate end_preview notifications on window close.

      _preview_window = Gtk.Window(title="Print Preview - " + NAME)  # Create Print Preview top-level window.
      _preview_window.set_transient_for(_parent_window if _parent_window is not None else self)
      _preview_window.set_default_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)  # Match main window initial dimensions.
      _preview_window.set_position(Gtk.WindowPosition.CENTER_ON_PARENT)  # Center preview over main window.

      _vertical_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)  # Stack toolbar above scrolled sheet.
      _preview_window.add(_vertical_box)

      # Build a standard Gtk.Toolbar matching the desktop Print Preview layout (Up, Down, Entry, (X of Y) | Fit/Zoom).
      _preview_toolbar = Gtk.Toolbar()  # Instantiate preview navigation and zoom toolbar.
      _preview_toolbar.set_style(Gtk.ToolbarStyle.ICONS)  # Match main window icon-only toolbar style.
      _icon_theme = Gtk.IconTheme.get_default()  # Query active icon theme for Fit Width icon availability.
      _fit_width_icon = "zoom-fit-width" if _icon_theme.has_icon("zoom-fit-width") else "zoom-fit-best"

      _prev_btn = Gtk.ToolButton(icon_name="go-up", label="Previous Page")  # Step back one page button.
      _next_btn = Gtk.ToolButton(icon_name="go-down", label="Next Page")  # Step forward one page button.
      _fit_page_btn = Gtk.ToggleToolButton()  # Highlightable Fit to Window toggle button.
      _fit_page_btn.set_icon_name("zoom-fit-best")
      _fit_page_btn.set_label("Fit to Window")
      _fit_width_btn = Gtk.ToggleToolButton()  # Highlightable Fit to Width toggle button.
      _fit_width_btn.set_icon_name(_fit_width_icon)
      _fit_width_btn.set_label("Fit to Width")
      _zoom_in_btn = Gtk.ToolButton(icon_name="zoom-in", label="Zoom In")  # Increase zoom button (+).
      _zoom_out_btn = Gtk.ToolButton(icon_name="zoom-out", label="Zoom Out")  # Decrease zoom button (-).
      _zoom_100_btn = Gtk.ToggleToolButton()  # Highlightable 100% normal-size toggle button (1).
      _zoom_100_btn.set_icon_name("zoom-original")
      _zoom_100_btn.set_label("100%")
      # _print_btn = Gtk.ToolButton(icon_name="document-print", label="Print")  # Print document button.
      for _tb_btn, _tb_tip in [
        (_prev_btn, "Previous Page"), (_next_btn, "Next Page"),
        (_fit_page_btn, "Fit to Window"), (_fit_width_btn, "Fit to Width"),
        (_zoom_in_btn, "Zoom In"), (_zoom_out_btn, "Zoom Out"),
        (_zoom_100_btn, "100%")  # , (_print_btn, "Print")
      ]:
        _tb_btn.set_tooltip_text(_tb_tip)  # Attach descriptive hover tooltip to each toolbar button.

      # Direct page number entry box paired with "(X of Y)" label.
      _page_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
      _page_box.set_margin_start(6)  # Widen gap between Down button and page number box to match GTK preview.
      _page_box.set_margin_end(8)
      _page_entry = Gtk.Entry()  # Editable 1-based page number jump box.
      _page_entry.set_width_chars(6)  # Widen page entry box to match native GTK preview proportions.
      _page_entry.set_max_width_chars(6)
      _page_entry.set_valign(Gtk.Align.CENTER)  # Prevent Gtk.Toolbar from stretching entry height vertically.
      _page_entry.set_alignment(0.0)
      _page_entry.set_tooltip_text("Enter page number and press Enter")
      _page_of_label = Gtk.Label()  # Display "(1 of N)" status text beside the page entry box.
      _page_box.pack_start(_page_entry, False, False, 0)
      _page_box.pack_start(_page_of_label, False, False, 0)
      _page_item = Gtk.ToolItem()  # Wrap page entry and counter label inside a Gtk.ToolItem.
      _page_item.add(_page_box)

      _group_spacer = Gtk.SeparatorToolItem()  # Visual gap separating page navigation from zoom buttons.
      _group_spacer.set_draw(False)
      _group_spacer.set_size_request(58, -1)

      for _item in [
        _prev_btn, _next_btn, _page_item,
        _group_spacer,
        _fit_page_btn, _fit_width_btn, _zoom_in_btn, _zoom_out_btn, _zoom_100_btn
        # , Gtk.SeparatorToolItem(), _print_btn
      ]:
        _preview_toolbar.insert(_item, -1)  # Append each control in exact desktop Print Preview order.
      _vertical_box.pack_start(_preview_toolbar, False, False, 0)

      _scrolled_window = Gtk.ScrolledWindow()  # Scrollable viewport around the previewed paper sheet.
      _scrolled_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
      _drawing_area = Gtk.DrawingArea()  # Canvas widget painting the theme backdrop, shadow, and paper sheet.
      _scrolled_window.add(_drawing_area)
      _vertical_box.pack_start(_scrolled_window, True, True, 0)

      def _refresh_navigation():
        #  Update page entry text, "(X of Y)" label, button highlights/sensitivity, canvas size, and redraw.
        _nav_result = None  # Initialize single-exit return value.
        _total_pages = max(1, len(_pages))  # Compute total paginated page count.
        _cur_page = _preview_state["page"]  # Read active 0-based page index.
        _mode = _preview_state["zoom_mode"]  # Read active zoom mode ("fit_page", "fit_width", "100", or "custom").
        _scale = _base_scale * _preview_state["zoom"]  # Compute effective screen pixels per 72-DPI point.
        _preview_state["syncing_ui"] = True  # Guard against recursive entry and toggle signals during sync.
        _page_entry.set_text(format(_cur_page + 1, "d"))  # Display 1-based active page number in entry box.
        _fit_page_btn.set_active(_mode == "fit_page")  # Highlight Fit to Window only when active.
        _fit_width_btn.set_active(_mode == "fit_width")  # Highlight Fit to Width only when active.
        _zoom_100_btn.set_active(_mode == "100")  # Highlight 100% only when active.
        _preview_state["syncing_ui"] = False
        _page_of_label.set_text(
          "(" + format(_cur_page + 1, "d") + " of " + format(_total_pages, "d") + ")"
        )  # Display "(X of Y)" counter beside the page entry box.
        _prev_btn.set_sensitive(_cur_page > 0)  # Enable Previous only when past page 1.
        _next_btn.set_sensitive(_cur_page < _total_pages - 1)  # Enable Next only before final page.
        _drawing_area.set_size_request(
          max(200, int(round(_sheet_width_pt * _scale)) + 40),
          max(200, int(round(_sheet_height_pt * _scale)) + 40)
        )  # Resize drawing canvas so scrollbars reflect zoomed paper dimensions plus 20px margins.
        _drawing_area.queue_draw()  # Request repaint of preview canvas.
        return _nav_result

      def _on_draw_preview(_drawing_widget, _cairo_context):
        #  Paint the centered white paper sheet with drop shadow on the main window's viewport backdrop.
        _alloc = _drawing_widget.get_allocation()  # Query current canvas dimensions in pixels.
        _scale = _base_scale * _preview_state["zoom"]  # Compute active scale factor from points to pixels.
        _scaled_w = _sheet_width_pt * _scale  # Compute zoomed sheet width in screen pixels.
        _scaled_h = _sheet_height_pt * _scale  # Compute zoomed sheet height in screen pixels.
        _offset_x = max(20.0, (float(_alloc.width) - _scaled_w) / 2.0)  # Center sheet horizontally on desk.
        _cairo_context.set_font_options(_font_options)
        _backdrop_widget = self._scrolled.get_child() if self._scrolled.get_child() is not None else self._scrolled
        Gtk.render_background(
          _backdrop_widget.get_style_context(), _cairo_context,
          0.0, 0.0, float(_alloc.width), float(_alloc.height)
        )  # Render the exact same viewport background colour visible around the page in the main window.
        _cairo_context.set_source_rgba(0.0, 0.0, 0.0, 0.4)  # Paint drop shadow matching .document-page CSS.
        _cairo_context.rectangle(_offset_x + 3.0, 23.0, _scaled_w, _scaled_h)
        _cairo_context.fill()
        _cairo_context.save()
        _cairo_context.translate(_offset_x, 20.0)  # Position sheet top-left corner with 20px top margin.
        _cairo_context.scale(_scale, _scale)  # Scale 72-DPI page points to zoomed screen pixels.
        _cairo_context.set_source_rgb(1.0, 1.0, 1.0)  # Fill paper sheet crisp white.
        _cairo_context.rectangle(0.0, 0.0, _sheet_width_pt, _sheet_height_pt)
        _cairo_context.fill()
        _cairo_context.set_source_rgb(0.0, 0.0, 0.0)  # Default ink colour to black.
        _render_page_to_cairo(_cairo_context, _preview_state["page"])  # Render active preview page.
        _cairo_context.restore()
        _draw_preview_result = True  # Indicate draw event was handled.
        return _draw_preview_result

      def _set_page(_target_page):
        #  Jump to _target_page clamped within valid page bounds.
        _step_result = None  # Initialize single-exit return value.
        _preview_state["page"] = max(0, min(len(_pages) - 1, int(_target_page)))  # Clamp target page index.
        _refresh_navigation()
        return _step_result

      def _on_page_entry_activate(_entry_widget):
        #  Parse typed 1-based page number on Enter and jump to that page (or restore current page if invalid).
        _entry_result = None  # Initialize single-exit return value.
        if not _preview_state["syncing_ui"]:
          _raw_text = _entry_widget.get_text().strip()  # Read user-entered page string.
          if _raw_text.isdigit():
            _set_page(int(_raw_text) - 1)  # Convert 1-based user input to 0-based page index and clamp.
          else:
            _refresh_navigation()  # Restore valid page number display when input is non-numeric.
        return _entry_result

      def _apply_zoom(_new_zoom, _new_mode):
        #  Update preview zoom multiplier and active mode highlight ("fit_page", "fit_width", "100", or "custom").
        _zoom_result = None  # Initialize single-exit return value.
        _preview_state["zoom"] = max(0.25, min(3.0, float(_new_zoom)))  # Clamp zoom multiplier within safe range.
        _preview_state["zoom_mode"] = _new_mode  # Update active toggle highlight state.
        _refresh_navigation()
        return _zoom_result

      def _compute_fit_zoom(_fit_mode):
        #  Compute zoom multiplier for "fit_width" or "fit_page" using current _scrolled_window dimensions.
        _view_w = max(240.0, float(_scrolled_window.get_allocated_width()) - 48.0)  # Available viewport width.
        _view_h = max(240.0, float(_scrolled_window.get_allocated_height()) - 48.0)  # Available viewport height.
        _zoom_w = _view_w / (_sheet_width_pt * _base_scale)  # Zoom factor required to fit width.
        if _fit_mode == "fit_page":
          _zoom_h = _view_h / (_sheet_height_pt * _base_scale)  # Zoom factor required to fit height.
          _fit_val = min(_zoom_w, _zoom_h)  # Choose smaller factor so whole page fits inside window.
        else:
          _fit_val = _zoom_w  # Fit sheet width to viewport width.
        return _fit_val

      def _on_mode_toggled(_btn, _target_mode):
        #  Activate Fit to Window, Fit to Width, or 100% zoom mode and keep its button highlighted.
        _mode_result = None  # Initialize single-exit return value.
        if not _preview_state["syncing_ui"]:
          if _target_mode == "100":
            _apply_zoom(1.0, "100")  # Set exact 100% scale and highlight 100% toggle.
          else:
            _apply_zoom(_compute_fit_zoom(_target_mode), _target_mode)  # Fit page or width and highlight toggle.
        return _mode_result

      def _on_viewport_resized(_widget, _alloc):
        #  Recompute zoom automatically on window resize while Fit to Window or Fit to Width is highlighted.
        _resize_result = None  # Initialize single-exit return value.
        _mode = _preview_state["zoom_mode"]
        if _mode in ("fit_page", "fit_width"):
          _new_fit = max(0.25, min(3.0, _compute_fit_zoom(_mode)))
          if abs(_new_fit - _preview_state["zoom"]) > 0.002:
            _preview_state["zoom"] = _new_fit
            _refresh_navigation()
        return _resize_result

      def _finish_preview(_closing_widget, _close_event=None):
        #  Notify GTK once that the print preview session has ended and close the window.
        if not _preview_closed[0]:
          _preview_closed[0] = True  # Guard against re-entrant destroy signals.
          _preview_context.end_preview()  # Signal GTK print operation that preview session finished.
          _preview_window.destroy()  # Destroy Print Preview window.
        _finish_result = False  # Allow default GTK teardown.
        return _finish_result

      # def _on_preview_print(_btn):
      #   #  Launch the standard GTK Print dialog directly from Print Preview and close preview when submitted.
      #   _print_btn_result = None  # Initialize single-exit return value.
      #   _sub_op = Gtk.PrintOperation()
      #   _sub_op.set_default_page_setup(_page_setup)
      #   _sub_op.connect("begin-print", lambda _op, _ctx: _op.set_n_pages(max(1, len(_pages))))
      #   _sub_op.connect("draw-page", _draw_page)
      #   _sub_res = _sub_op.run(Gtk.PrintOperationAction.PRINT_DIALOG, _preview_window)
      #   if _sub_res != Gtk.PrintOperationResult.CANCEL:
      #     _finish_preview(_preview_window)  # Close preview window once print job is submitted.
      #   return _print_btn_result

      _prev_btn.connect("clicked", lambda _w: _set_page(_preview_state["page"] - 1))
      _next_btn.connect("clicked", lambda _w: _set_page(_preview_state["page"] + 1))
      _page_entry.connect("activate", _on_page_entry_activate)
      _fit_page_btn.connect("toggled", _on_mode_toggled, "fit_page")
      _fit_width_btn.connect("toggled", _on_mode_toggled, "fit_width")
      _zoom_in_btn.connect("clicked", lambda _w: _apply_zoom(_preview_state["zoom"] + 0.15, "custom"))
      _zoom_out_btn.connect("clicked", lambda _w: _apply_zoom(_preview_state["zoom"] - 0.15, "custom"))
      _zoom_100_btn.connect("toggled", _on_mode_toggled, "100")
      # _print_btn.connect("clicked", _on_preview_print)
      _scrolled_window.connect("size-allocate", _on_viewport_resized)
      _preview_window.connect("delete-event", _finish_preview)
      _drawing_area.connect("draw", _on_draw_preview)

      _refresh_navigation()
      _preview_window.show_all()
      _preview_window.set_focus(None)  # Clear initial focus so no toolbar button is highlighted on open.
      _result = True  # Indicate custom preview window handled the preview signal.
      return _result

    # Connect print lifecycle signals and execute modal print dialog.
    _operation.connect("begin-print", _begin_print)
    _operation.connect("draw-page", _draw_page)
    _operation.connect("preview", _on_preview)
    _print_result = _operation.run(Gtk.PrintOperationAction.PRINT_DIALOG, self)
    if _chosen_dimensions[0] is not None and _print_result != Gtk.PrintOperationResult.CANCEL:
      _new_width_twips = int(round(_chosen_dimensions[0][0] * 20.0))  # Convert chosen width to twips.
      _new_height_twips = int(round(_chosen_dimensions[0][1] * 20.0))  # Convert chosen height to twips.
      if _new_width_twips != self._model.paper_width or _new_height_twips != self._model.paper_height:
        _sel_start, _sel_end = self._get_model_selection()  # Capture current selection bounds.
        self._model._push_undo(_sel_start)  # Snapshot document before updating paper geometry.
        self._model.paper_width = _new_width_twips
        self._model.paper_height = _new_height_twips
        self._model.modified = True
        self._sync_view_from_model(_sel_start, _sel_end)  # Re-render editor with updated paper dimensions.
    if _print_result == Gtk.PrintOperationResult.ERROR:
      _print_error = _operation.get_error()  # Query error details from print operation.
      _error_message = _print_error.message if _print_error is not None else "Unknown print error."
      _error_dialog = Gtk.MessageDialog(
        transient_for=self, modal=True, message_type=Gtk.MessageType.ERROR,
        buttons=Gtk.ButtonsType.OK, text="Print Error"
      )
      _error_dialog.format_secondary_text(_error_message)
      _error_dialog.run()
      _error_dialog.destroy()
    return _result

#   def _on_print(self, _widget):
#     #  Paginate and print the styled document model with editable embedded page setup.
#     _result = None  # Initialize single-exit return value.
#     _operation = Gtk.PrintOperation()
#     _operation.set_embed_page_setup(True)
#     _page_setup = Gtk.PageSetup()
#     _paper_width_pt = float(self._model.paper_width) / 20.0
#     _paper_height_pt = float(self._model.paper_height) / 20.0
#     _is_landscape = _paper_width_pt > _paper_height_pt
#     _base_width_pt = _paper_height_pt if _is_landscape else _paper_width_pt
#     _base_height_pt = _paper_width_pt if _is_landscape else _paper_height_pt
#     _paper_size = self._resolve_paper_size(_base_width_pt, _base_height_pt)
#     _page_setup.set_paper_size(_paper_size)
#     _page_setup.set_orientation(
#       Gtk.PageOrientation.LANDSCAPE if _is_landscape else Gtk.PageOrientation.PORTRAIT
#     )
#     _page_setup.set_left_margin(0.0, Gtk.Unit.POINTS)
#     _page_setup.set_right_margin(0.0, Gtk.Unit.POINTS)
#     _page_setup.set_top_margin(0.0, Gtk.Unit.POINTS)
#     _page_setup.set_bottom_margin(0.0, Gtk.Unit.POINTS)
#     _operation.set_default_page_setup(_page_setup)
#     _pages = []
#     _chosen_dimensions = [None]

#     def _escape_markup(_text):
#       #  Strip invalid XML control characters and escape XML entities for Pango markup.
#       _clean_characters = []
#       for _character in _text:
#         _code_point = ord(_character)
#         if _code_point >= 32 or _character in (u"\t", u"\n"):
#           _clean_characters.append(_character)
#       _clean_text = u"".join(_clean_characters)
#       _escaped_text = (
#         _clean_text.replace(u"&", u"&amp;")
#         .replace(u"<", u"&lt;")
#         .replace(u">", u"&gt;")
#         .replace(u'"', u"&quot;")
#         .replace(u"'", u"&apos;")
#       )
#       _escaped_result = _escaped_text
#       return _escaped_result

#     def _build_run_markup(_run, _text, _allow_underline=True):
#       #  Wrap a text segment in a Pango span tag matching the run's style attributes.
#       if getattr(_run, "hidden", False):
#         _markup_result = u""  # Omit hidden text (\v) from printed and previewed pages.
#       else:
#         _use_underline = _run.underline and _allow_underline
#         _script_mode = getattr(_run, "script", "normal")
#         if _script_mode == "super":
#           _effective_size = max(1.0, _run.size * 0.68)  # Scale superscript font size to 68%.
#           _rise_pango = int(round(0.42 * _run.size * Pango.SCALE))  # Raise superscript baseline.
#         elif _script_mode == "sub":
#           _effective_size = max(1.0, _run.size * 0.68)  # Scale subscript font size to 68%.
#           _rise_pango = int(round(-0.22 * _run.size * Pango.SCALE))  # Lower subscript baseline.
#         else:
#           _effective_size = _run.size
#           _rise_pango = 0
#         _attributes = [
#           u'font_family="' + _escape_markup(_run.font) + u'"',
#           u'size="' + format(int(round(_effective_size * Pango.SCALE)), "d") + u'"',
#           u'rise="' + format(_rise_pango, "d") + u'"',
#           u'weight="' + (u"bold" if _run.bold else u"normal") + u'"',
#           u'style="' + (u"italic" if _run.italic else u"normal") + u'"',
#           u'underline="' + (u"single" if _use_underline else u"none") + u'"',
#           u'strikethrough="' + (u"true" if getattr(_run, "strike", False) else u"false") + u'"'
#         ]
#         if _run.rgba is not None:
#           _red_hex = format(int(round(_run.rgba[0] * 255)), "02x")
#           _green_hex = format(int(round(_run.rgba[1] * 255)), "02x")
#           _blue_hex = format(int(round(_run.rgba[2] * 255)), "02x")
#           _attributes.append(u'foreground="#' + _red_hex + _green_hex + _blue_hex + u'"')
#         _markup_result = u"<span " + u" ".join(_attributes) + u">" + _escape_markup(_text) + u"</span>"
#       return _markup_result

#     def _create_paragraph_entries(_context, _paragraph_index, _content_width):
#       #  Measure Pango layouts using Gtk.TextView's exact 96-DPI context, marker prefix, and _build_tabs array.
#       _entry_result = None  # Initialize single-exit return value.
#       _paragraph_item = self._model.paragraphs[_paragraph_index]  # Fetch target paragraph from document model.
#       _marker_raw = self._model._format_list_marker(_paragraph_index)  # Build bullet or sequence marker with trailing tab.
#       _marker_label = _marker_raw.rstrip(u"\t")  # Extract visible bullet or numeral without trailing tab.
#       _is_list = (_paragraph_item.list_style != "none" and len(_marker_label) > 0)  # True for active list items.
#       _pixels_per_twip = 96.0 / 1440.0  # Convert twips (1440 per inch) to 96-DPI screen pixels.
#       _pt_per_px = 72.0 / 96.0  # Scale factor from 96-DPI screen pixels to 72-DPI print points.
#       _hanging_px = int(round(360.0 * _pixels_per_twip))  # Standard 0.25-inch (24 px) hanging list marker offset.

#       # Compute exact 96-DPI pixel wrap width and margins matching _sync_view_from_model.
#       _sheet_width_px = max(200, int(round(self._model.paper_width * _pixels_per_twip)))  # Sheet width in pixels.
#       _left_margin_px = max(0, int(round(self._model.margin_left * _pixels_per_twip)))  # Printable left margin in pixels.
#       _right_margin_px = max(0, int(round(self._model.margin_right * _pixels_per_twip)))  # Printable right margin in pixels.
#       _list_left_twips = 720 if _is_list else 0  # Lists reserve 0.5 inches (720 twips) for the marker column.
#       _base_left_px = int(round((_list_left_twips + _paragraph_item.left_indent) * _pixels_per_twip))  # Body X in px.
#       _right_indent_px = int(round(max(0, getattr(_paragraph_item, "right_indent", 0)) * _pixels_per_twip))  # Right indent.
#       _usable_width_px = max(
#         1, _sheet_width_px - (_left_margin_px + _base_left_px) - (_right_margin_px + _right_indent_px)
#       )  # Exact wrap width in 96-DPI pixels matching Gtk.TextView.

#       _left_margin_points = float(_left_margin_px) * _pt_per_px  # Printable left margin in 72-DPI points.
#       _base_left_points = max(0.0, _left_margin_points + (float(_base_left_px) * _pt_per_px))  # Body X in 72-DPI points.
#       _user_first_px = int(round(float(_paragraph_item.first_indent) * _pixels_per_twip))  # Signed first-line indent.
#       _line1_indent_px = (-_hanging_px + _user_first_px) if _is_list else _user_first_px  # Match Gtk.TextView indent.
#       # Build styled marker markup and measure its exact pixel width for _build_tabs when _is_list is True.
#       _marker_width_px = 0  # Track rendered pixel width of visible bullet or numeral.
#       _markup_chunks = []  # Collect Pango span markup strings across marker and body runs.
#       if _is_list:
#         _explicit_marker = getattr(_paragraph_item, "list_marker_style", None)  # Fetch optional explicit marker style.
#         if _explicit_marker is not None:
#           _base_marker_run = _explicit_marker  # Prefer explicit marker formatting stored on the paragraph.
#         elif _paragraph_item.runs:
#           _base_marker_run = _paragraph_item.runs[0]  # Fall back to first text run's font and size.
#         else:
#           _base_marker_run = self._model._style_at(_paragraph_index, 0)  # Fall back to active style on empty lines.
#         _marker_run = _base_marker_run._clone(_base_marker_run.text)  # Clone style before clearing text decorations.
#         _marker_run.underline = False  # Never underline list markers.
#         _marker_run.strike = False  # Never strike through list markers.
#         _marker_run.hidden = False  # Keep list markers visible.
#         _marker_run.script = "normal"  # Keep list markers on normal baseline.

#         _measure_layout = self._textview.create_pango_layout("")  # Measure visible marker width at 96 DPI.
#         _measure_layout.set_markup(_build_run_markup(_marker_run, _marker_label, False))  # Format marker glyph only.
#         _, _marker_logical = _measure_layout.get_extents()  # Query logical bounding box in Pango units.
#         _marker_width_px = int(round(float(_marker_logical.width) / float(Pango.SCALE)))  # Convert width to pixels.
#         _markup_chunks.append(_build_run_markup(_marker_run, _marker_raw, False))  # Prepend marker + tab to paragraph.

#       # Configure paragraph layout at 96 DPI using the shared _build_tabs method so every stop matches Gtk.TextView.
#       _layout = self._textview.create_pango_layout("")  # Use editor 96-DPI context so line wraps match 100%.
#       _layout.set_wrap(Pango.WrapMode.WORD_CHAR)  # Match Gtk.TextView word-then-character wrapping.
#       _layout.set_width(_usable_width_px * Pango.SCALE)  # Set exact 96-DPI pixel wrap width.

#       _base_pt = max([_run.size for _run in _paragraph_item.runs]) if _paragraph_item.runs else float(self._model.default_size)
#       _line_mult = max(1.0, float(getattr(_paragraph_item, "line_spacing", 240)) / 240.0)  # Line spacing multiplier.
#       _extra_leading_px = int(round((_line_mult - 1.0) * _base_pt * (96.0 / 72.0)))  # Extra inter-line pixels.
#       _layout.set_spacing(max(0, _extra_leading_px) * Pango.SCALE)  # Apply inter-line spacing in Pango units.

#       _alignment_map = {
#         "left": Pango.Alignment.LEFT,  # Map left justification to Pango.Alignment.LEFT.
#         "center": Pango.Alignment.CENTER,  # Map center justification to Pango.Alignment.CENTER.
#         "right": Pango.Alignment.RIGHT,  # Map right justification to Pango.Alignment.RIGHT.
#         "justify": Pango.Alignment.LEFT  # Use left alignment paired with set_justify(True) for full justification.
#       }
#       _layout.set_alignment(_alignment_map.get(_paragraph_item.align, Pango.Alignment.LEFT))  # Set paragraph alignment.
#       _layout.set_justify(_paragraph_item.align == "justify")  # Enable full justification when requested.
#       if _line1_indent_px != 0:
#         _layout.set_indent(_line1_indent_px * Pango.SCALE)  # Apply hanging list or first-line indent in Pango units.
#       _layout.set_tabs(self._build_tabs(_paragraph_item, _is_list, 96.0, _marker_width_px))  # Reuse shared tab builder.

#       # Append body text runs (or zero-width space on empty non-list lines to preserve line height).
#       if _paragraph_item.runs:
#         for _run in _paragraph_item.runs:
#           if len(_run.text) > 0:
#             _markup_chunks.append(_build_run_markup(_run, _run.text, True))  # Format non-empty run span.
#       if not _markup_chunks:
#         _empty_run = self._model._style_at(_paragraph_index, 0)  # Resolve active style for empty line height.
#         _markup_chunks.append(_build_run_markup(_empty_run, u"\u200b", False))  # Preserve empty line height.
#       _layout.set_markup(u"".join(_markup_chunks))  # Set combined Pango markup on paragraph layout.

#       _entries = [(_layout, _base_left_points)]  # Single unified layout per paragraph matching Gtk.TextView.
#       _entry_result = (_layout, _entries)  # Package body layout and drawing entries tuple.
#       return _entry_result

#     def _begin_print(_print_operation, _context):
#       #  Pre-measure every visible paragraph layout and paginate in 72-DPI points honoring \pagebb and \keepn.
#       _begin_result = None  # Initialize single-exit return value.
#       del _pages[:]
#       _active_setup = _context.get_page_setup()
#       _physical_width_pt = float(_context.get_width())
#       _physical_height_pt = float(_context.get_height())
#       if _active_setup is not None:
#         # Add page setup margins back so _physical_width_pt and _physical_height_pt reflect full sheet size.
#         _physical_width_pt += (
#           float(_active_setup.get_left_margin(Gtk.Unit.POINTS))
#           + float(_active_setup.get_right_margin(Gtk.Unit.POINTS))
#         )
#         _physical_height_pt += (
#           float(_active_setup.get_top_margin(Gtk.Unit.POINTS))
#           + float(_active_setup.get_bottom_margin(Gtk.Unit.POINTS))
#         )
#       _chosen_dimensions[0] = (_physical_width_pt, _physical_height_pt)
#       _new_width_twips = int(round(_physical_width_pt * 20.0))
#       _new_height_twips = int(round(_physical_height_pt * 20.0))
#       if _new_width_twips != self._model.paper_width or _new_height_twips != self._model.paper_height:
#         # Sync updated paper dimensions from Print Setup back into the document model.
#         _sel_start, _sel_end = self._get_model_selection()
#         self._model._push_undo(_sel_start)
#         self._model.paper_width = _new_width_twips
#         self._model.paper_height = _new_height_twips
#         self._model.modified = True
#         self._sync_view_from_model(_sel_start, _sel_end)

#       _margin_left_pt = float(self._model.margin_left) / 20.0
#       _margin_right_pt = float(self._model.margin_right) / 20.0
#       _margin_top_pt = float(self._model.margin_top) / 20.0
#       _margin_bottom_pt = float(self._model.margin_bottom) / 20.0
#       _content_width = max(1.0, _physical_width_pt - _margin_left_pt - _margin_right_pt)
#       _content_height = max(1.0, _physical_height_pt - _margin_top_pt - _margin_bottom_pt)

#       # Measure each visible paragraph's 96-DPI Pango layout and omit fully hidden paragraphs.
#       _pt_per_px = 72.0 / 96.0
#       _measured = []
#       for _paragraph_index in range(len(self._model.paragraphs)):
#         _para_item = self._model.paragraphs[_paragraph_index]
#         _all_runs_hidden = (
#           len(_para_item.runs) > 0
#           and all(getattr(_run, "hidden", False) for _run in _para_item.runs)
#         )  # Skip paragraphs whose text runs are 100% hidden (\v).
#         if not _all_runs_hidden:
#           _space_before_pt = max(0.0, float(getattr(_para_item, "space_before", 0)) / 20.0)
#           _space_after_pt = max(0.0, float(getattr(_para_item, "space_after", 0)) / 20.0)
#           _body_layout, _entries = _create_paragraph_entries(_context, _paragraph_index, _content_width)
#           _, _logical_rectangle = _body_layout.get_extents()
#           _paragraph_height = (float(_logical_rectangle.height) / float(Pango.SCALE)) * _pt_per_px
#           _measured.append((_para_item, _space_before_pt, _paragraph_height, _space_after_pt, _entries))

#       # Flow measured paragraphs across pages while keeping \keepn chains together.
#       _current_page = []
#       _cursor_vertical = _margin_top_pt
#       _para_count = len(_measured)
#       for _paragraph_index in range(_para_count):
#         _para_item, _space_before_pt, _paragraph_height, _space_after_pt, _entries = _measured[_paragraph_index]
#         if _current_page and bool(getattr(_para_item, "page_break_before", False)):
#           _pages.append(_current_page)  # Start a fresh page when \pagebb is set on the paragraph.
#           _current_page = []
#           _cursor_vertical = _margin_top_pt
#         _effective_before_pt = _space_before_pt if _current_page else 0.0  # Suppress space_before at top of page.
#         _required_height = _effective_before_pt + _paragraph_height
#         if bool(getattr(_para_item, "keep_next", False)) and (_paragraph_index + 1) < _para_count:
#           # Accumulate following chained paragraphs so headings stay attached to body text.
#           _chain_index = _paragraph_index + 1
#           _chain_done = False
#           while _chain_index < _para_count and not _chain_done:
#             _next_item, _next_before, _next_height, _, _ = _measured[_chain_index]
#             if _chain_index > (_paragraph_index + 1) and bool(getattr(_next_item, "page_break_before", False)):
#               _chain_done = True  # Stop chain before a subsequent explicit page break.
#             else:
#               _required_height += _measured[_chain_index - 1][3] + _next_before + _next_height
#               if not bool(getattr(_next_item, "keep_next", False)) or _required_height >= _content_height:
#                 _chain_done = True
#               _chain_index += 1
#           _required_height = min(_required_height, _content_height)
#         if _current_page and (_cursor_vertical + _required_height) > (_margin_top_pt + _content_height):
#           _pages.append(_current_page)  # Break page when the paragraph or keep-next chain overflows.
#           _current_page = []
#           _cursor_vertical = _margin_top_pt
#           _effective_before_pt = 0.0
#         _cursor_vertical += _effective_before_pt
#         for _entry_layout, _entry_left in _entries:
#           _current_page.append((_entry_layout, _entry_left, _cursor_vertical))
#         _cursor_vertical += _paragraph_height + _space_after_pt

#       if _current_page:
#         _pages.append(_current_page)
#       if not _pages:
#         _pages.append([])
#       _print_operation.set_n_pages(len(_pages))
#       return _begin_result

#     def _draw_page(_print_operation, _context, _page_number):
#       #  Render the requested print or native preview page onto Gtk.PrintContext's Cairo context.
#       _draw_result = None  # Initialize single-exit return value.
#       if 0 <= _page_number < len(_pages):
#         _cairo_context = _context.get_cairo_context()
#         _pt_per_px = 72.0 / 96.0  # Convert 96-DPI Pango layout coordinates to 72-DPI print points.
#         for _layout, _position_horizontal, _position_vertical in _pages[_page_number]:
#           _cairo_context.save()
#           _cairo_context.move_to(_position_horizontal, _position_vertical)
#           _cairo_context.scale(_pt_per_px, _pt_per_px)
#           PangoCairo.update_layout(_cairo_context, _layout)
#           PangoCairo.show_layout(_cairo_context, _layout)
#           _cairo_context.restore()
#       return _draw_result

#     # Prefer the desktop's external PDF previewer (Atril/Evince) when installed, falling back to built-in preview.
#     _gtk_settings = Gtk.Settings.get_default()
#     _preview_cmd = _gtk_settings.get_property("gtk-print-preview-command") if _gtk_settings is not None else ""
#     _cmd_binary = _preview_cmd.split()[0] if _preview_cmd and _preview_cmd.strip() else ""
#     _has_external_preview = bool(_cmd_binary and GLib.find_program_in_path(_cmd_binary) is not None)
#     if not _has_external_preview and _gtk_settings is not None:
#       for _candidate in ("evince", "atril"):
#         if GLib.find_program_in_path(_candidate) is not None:
#           _gtk_settings.set_property(
#             "gtk-print-preview-command", _candidate + " --unlink-tempfile --preview --print-settings %s %f"
#           )
#           _has_external_preview = True

#     _operation.connect("begin-print", _begin_print)
#     _operation.connect("draw-page", _draw_page)
#     if not _has_external_preview:
#       _operation.connect("preview", _on_preview)  # Fall back to self-contained Cairo previewer.

#     _print_result = _operation.run(Gtk.PrintOperationAction.PRINT_DIALOG, self)
#     if _chosen_dimensions[0] is not None and _print_result != Gtk.PrintOperationResult.CANCEL:
#       _new_width_twips = int(round(_chosen_dimensions[0][0] * 20.0))
#       _new_height_twips = int(round(_chosen_dimensions[0][1] * 20.0))
#       if _new_width_twips != self._model.paper_width or _new_height_twips != self._model.paper_height:
#         _sel_start, _sel_end = self._get_model_selection()
#         self._model._push_undo(_sel_start)
#         self._model.paper_width = _new_width_twips
#         self._model.paper_height = _new_height_twips
#         self._model.modified = True
#         self._sync_view_from_model(_sel_start, _sel_end)
#     if _print_result == Gtk.PrintOperationResult.ERROR:
#       _print_error = _operation.get_error()
#       _error_message = _print_error.message if _print_error is not None else "Unknown print error."
#       _error_dialog = Gtk.MessageDialog(
#         transient_for=self, modal=True, message_type=Gtk.MessageType.ERROR,
#         buttons=Gtk.ButtonsType.OK, text="Print Error"
#       )
#       _error_dialog.format_secondary_text(_error_message)
#       _error_dialog.run()
#       _error_dialog.destroy()
#     return _result

  def _update_title(self):
    # Show the base filename (or Untitled) and an asterisk when unsaved changes exist.
    _base = os.path.basename(self._current_file) if self._current_file else "Untitled"
    _star = "*" if self._model.modified else ""
    self.set_title(_star + _base + " - " + NAME)

  def _on_line_spacing_toggled(self, _widget, _line_spacing):
    # Apply the selected paragraph line spacing across all paragraphs in the selection.
    if not self._updating_toolbar and _widget.get_active():
      _start_pos, _end_pos = self._get_model_selection()  # Fetch paragraph range spanned by selection.
      self._model._push_undo(_start_pos)  # Save undo snapshot before modifying paragraph line spacing.
      self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _line_spacing=_line_spacing)
      self._sync_view_from_model(_start_pos, _end_pos)  # Refresh view while preserving current selection.
    return

  def _on_new(self, _widget):
    # Reset the workspace to a blank document after confirming any unsaved changes.
    if self._confirm_discard():
      self._model._clear()  # Reset document content, geometry, and active styles to defaults.
      self._current_file = None  # Clear active file path for new untitled document.
      self._pending_style = None  # Clear any pending character style override.
      self._pending_style_is_named = False
      self._rebuild_style_combo()  # Restore style dropdown to default PARAGRAPH_STYLES.
      self._sync_view_from_model((0, 0), (0, 0))  # Re-render empty Normal document.
      self._textview.grab_focus()  # Set focus to the text view.
    _result = None
    return _result

  def _on_open(self, _widget):
    #  Reset workspace (matching original v0.2 behavior) and open a chosen RTF or text file.
    if self._confirm_discard():
      self._model._clear()  # Reset document content, geometry, and styles to defaults.
      self._current_file = None  # Clear active file path before showing file chooser.
      self._rebuild_style_combo()  # Reset style dropdown back to default PARAGRAPH_STYLES.
      self._sync_view_from_model((0, 0), (0, 0))  # Render blank document workspace.
      _dialog = Gtk.FileChooserDialog(title="Open", parent=self, action=Gtk.FileChooserAction.OPEN)
      _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OPEN, Gtk.ResponseType.OK)
      self._add_file_filters(_dialog)
      if _dialog.run() == Gtk.ResponseType.OK:
        self._load_file(_dialog.get_filename())  # Load selected file and merge any stylesheet entries.
      _dialog.destroy()
    _result = None
    return _result

  def _on_ruler_motion(self, _widget, _event):
    #  Update live indent marker or tab-stop preview position while dragging along the ruler bar.
    _result = False  # Initialize single-exit return value.
    _drag_state = getattr(self, "_ruler_drag", None)  # Inspect active ruler drag state.
    if _drag_state is not None:
      _alloc = _widget.get_allocation()  # Query ruler widget dimensions.
      _sheet_left, _sheet_width, _printable_start, _printable_end, _active_para = self._ruler_geometry(_widget)
      _snap = not bool(_event.state & Gdk.ModifierType.MOD1_MASK)  # Snap to 1/8-inch grid unless Alt is held.
      if _drag_state.get("kind") == "indent":
        _twips_per_px = 1440.0 / 96.0  # Convert screen pixels back to twips at 96 DPI.
        _printable_twips = int(max(720, self._model.paper_width - self._model.margin_left - self._model.margin_right))
        _is_list = (_active_para.list_style != "none")  # Check whether active paragraph is a list item.
        _marker_kind = _drag_state.get("marker", "")  # Identify which indent marker is being dragged.
        if _marker_kind in ("left", "hanging"):
          _raw_from_margin = int(round((float(_event.x) - float(_printable_start)) * _twips_per_px))
          if _snap:
            _raw_from_margin = int(round(float(_raw_from_margin) / 180.0)) * 180
          _new_left = (_raw_from_margin - 720) if _is_list else _raw_from_margin
          _min_left = -720 if _is_list else 0  # Clamp bottom-left marker at 0 (printable left margin).
          _max_left = max(_min_left, _printable_twips - int(_drag_state["right_twips"]) - 720)
          _clamped_left = max(_min_left, min(_max_left, _new_left))
          _drag_state["left_twips"] = _clamped_left
          if _marker_kind == "hanging":
            # Keep the top first-line marker stationary while moving the body left indent.
            _orig_left = int(_drag_state["orig_left_twips"])
            _orig_first = int(_drag_state["orig_first_twips"])
            _drag_state["first_twips"] = _orig_first - (_clamped_left - _orig_left)
          else:
            _drag_state["first_twips"] = int(_drag_state["orig_first_twips"])
        elif _marker_kind == "first":
          _raw_from_margin = int(round((float(_event.x) - float(_printable_start)) * _twips_per_px))
          if _snap:
            _raw_from_margin = int(round(float(_raw_from_margin) / 180.0)) * 180
          _left_now = int(_drag_state["left_twips"])
          _new_first = (_raw_from_margin - 360 - _left_now) if _is_list else (_raw_from_margin - _left_now)
          _min_sheet = -int(self._model.margin_left)  # Allow negative hanging indent back to paper sheet edge.
          _min_first = (_min_sheet - 360 - _left_now) if _is_list else (_min_sheet - _left_now)
          _max_first = max(_min_first, _printable_twips - _left_now - int(_drag_state["right_twips"]) - 360)
          _drag_state["first_twips"] = max(_min_first, min(_max_first, _new_first))
        elif _marker_kind == "right":
          _raw_from_right = int(round((float(_printable_end) - float(_event.x)) * _twips_per_px))
          if _snap:
            _raw_from_right = int(round(float(_raw_from_right) / 180.0)) * 180
          _left_col = (720 + int(_drag_state["left_twips"])) if _is_list else int(_drag_state["left_twips"])
          _max_right = max(0, _printable_twips - _left_col - 720)  # Leave at least 0.5 in body width.
          _drag_state["right_twips"] = max(0, min(_max_right, _raw_from_right))
      else:
        _drag_state["pos_twips"] = self._ruler_pixels_to_twips(_event.x, _printable_start, _snap)
        _drag_state["torn_off"] = (_event.y < -6.0 or _event.y > float(_alloc.height) + 6.0)
      _widget.queue_draw()
      _result = True
    return _result
  def _on_ruler_press(self, _widget, _event):
    # Handle left-clicks to drag indent markers or place/drag Left tab stops, double-clicks for dialogs, and right-clicks to remove tab stops.
    _result = False  # Initialize single-exit return value.
    if _event.button in (1, 3):  # Handle left mouse button drags/clicks and right mouse button tab removal.
      _alloc = _widget.get_allocation()  # Query current ruler widget height for top/bottom hit zones.
      _sheet_left, _sheet_width, _printable_start, _printable_end, _active_para = self._ruler_geometry(_widget)
      _pixels_per_twip = 96.0 / 1440.0  # Screen conversion factor at 96 DPI.
      if _event.button == 3:
        if _event.type == Gdk.EventType.BUTTON_PRESS and _sheet_left <= _event.x <= (_sheet_left + _sheet_width):
          _stops = list(getattr(_active_para, "tab_stops", []))  # Copy active paragraph tab stops.
          _hit_index = -1  # Index of right-clicked tab stop, or -1 if none.
          _best_dist = 7.0  # Maximum hit radius in pixels.
          _index = 0
          while _index < len(_stops):
            _stop_twips, _stop_align = _stops[_index]
            _stop_x = _printable_start + (float(_stop_twips) * _pixels_per_twip)  # Stop position in pixels.
            _dist = abs(float(_event.x) - _stop_x)  # Distance from right-click to tab marker.
            if _dist <= _best_dist:
              _best_dist = _dist  # Record closest matching tab stop within 7 pixels.
              _hit_index = _index
            _index += 1
          if _hit_index >= 0:
            _removed_pos = _stops[_hit_index][0]  # Twip offset of the right-clicked tab stop.
            _start_pos, _end_pos = self._get_model_selection()  # Fetch active paragraph selection bounds.
            _first_para = min(_start_pos[0], _end_pos[0])  # First selected paragraph index.
            _last_para = max(_start_pos[0], _end_pos[0])  # Last selected paragraph index.
            self._model._push_undo(_start_pos)  # Snapshot document before removing the tab stop.
            _para_idx = _first_para
            while _para_idx <= _last_para:
              _target_para = self._model.paragraphs[_para_idx]  # Fetch target paragraph in selection.
              _target_para.tab_stops = [
                (_p, _a) for (_p, _a) in getattr(_target_para, "tab_stops", []) if _p != _removed_pos
              ]  # Remove matching tab stop from paragraph.
              _para_idx += 1
            self._model.modified = True  # Mark document as modified after removing tab stop.
            self._sync_view_from_model(_start_pos, _end_pos)  # Re-apply Pango tab arrays and redraw ruler.
            _result = True
      else:
        _is_list = (_active_para.list_style != "none")  # True when active paragraph uses list markers.
        _left_twips = int(getattr(_active_para, "left_indent", 0))  # Read active left indent in twips.
        _first_twips = int(getattr(_active_para, "first_indent", 0))  # Read active first-line indent in twips.
        _right_twips = int(getattr(_active_para, "right_indent", 0))  # Read active right indent in twips.

        if _is_list:
          _body_x = _printable_start + (float(720 + _left_twips) * _pixels_per_twip)  # List body X position.
          _first_x = _printable_start + (float(360 + _left_twips + _first_twips) * _pixels_per_twip)  # Marker X.
        else:
          _body_x = _printable_start + (float(_left_twips) * _pixels_per_twip)  # Normal left indent X.
          _first_x = _printable_start + (float(_left_twips + _first_twips) * _pixels_per_twip)  # First-line X.
        _right_x = _printable_end - (float(_right_twips) * _pixels_per_twip)  # Right indent X position.

        _band_top = 4.0  # Top Y coordinate of ruler scale band.
        _band_bottom = _band_top + max(12.0, float(_alloc.height) - 8.0)  # Bottom Y coordinate of ruler band.
        _bot_y = round(_band_bottom) + 1.5  # Bottom edge of lower indent markers.
        _mid_y = float(_alloc.height) / 2.0  # Split ruler vertically between top first-line and bottom markers.
        _hit_indent = None  # Store "first", "hanging", "left", or "right" if an indent marker was clicked.
        if _event.y <= _mid_y and abs(float(_event.x) - _first_x) <= 7.0:
          _hit_indent = "first"  # Top downward pentagon controls first-line indentation.
        elif _event.y > _mid_y:
          _dist_left = abs(float(_event.x) - _body_x)
          _dist_right = abs(float(_event.x) - _right_x)
          if _dist_left <= 7.0 and _dist_left <= _dist_right:
            if float(_event.y) >= (_bot_y - 4.0):
              _hit_indent = "left"  # Bottom rectangular block moves left_indent + first_indent together.
            else:
              _hit_indent = "hanging"  # Middle upward pentagon moves body left_indent while keeping first line fixed.
          elif _dist_right <= 7.0:
            _hit_indent = "right"  # Bottom-right pentagon controls right indentation.
        if _hit_indent is not None:
          if _event.type == Gdk.EventType._2BUTTON_PRESS:
            self._ruler_drag = None  # Cancel drag preview before opening Paragraph dialog.
            _widget.queue_draw()
            self._on_paragraph_dialog(None)  # Open Paragraph dialog on double-click of an indent marker.
          elif _event.type == Gdk.EventType.BUTTON_PRESS:
            self._ruler_drag = {
              "kind": "indent",
              "marker": _hit_indent,
              "left_twips": _left_twips,
              "first_twips": _first_twips,
              "orig_left_twips": _left_twips,
              "orig_first_twips": _first_twips,
              "right_twips": _right_twips
            }  # Begin live indent marker drag preview.
            _widget.queue_draw()
          _result = True
        elif _sheet_left <= _event.x <= (_sheet_left + _sheet_width):
          if _event.type == Gdk.EventType._2BUTTON_PRESS:
            self._ruler_drag = None  # Cancel drag preview before opening Tabs dialog.
            _widget.queue_draw()
            self._on_tabs_dialog(None)  # Display Tabs dialog on double-click of ruler track.
            _result = True
          elif _event.type == Gdk.EventType.BUTTON_PRESS:
            _stops = list(getattr(_active_para, "tab_stops", []))  # Copy active paragraph tab stops.
            _hit_index = -1  # Index of clicked tab stop, or -1 if none.
            _best_dist = 7.0  # Maximum hit radius in pixels.
            _index = 0
            while _index < len(_stops):
              _stop_twips, _stop_align = _stops[_index]
              _stop_x = _printable_start + (float(_stop_twips) * _pixels_per_twip)  # Stop position in pixels.
              _dist = abs(float(_event.x) - _stop_x)  # Distance from click to tab marker.
              if _dist <= _best_dist:
                _best_dist = _dist  # Record closest matching tab stop.
                _hit_index = _index
              _index += 1

            _snap = not bool(_event.state & Gdk.ModifierType.MOD1_MASK)  # Snap to 1/8-inch grid unless Alt held.
            if _hit_index >= 0:
              _pos_twips, _align = _stops[_hit_index]
              self._ruler_drag = {
                "kind": "tab",
                "index": _hit_index,
                "pos_twips": _pos_twips,
                "align": "left",
                "torn_off": False
              }  # Drag existing Left tab stop.
            else:
              _new_twips = self._ruler_pixels_to_twips(_event.x, _printable_start, _snap)  # Convert click X to twips.
              self._ruler_drag = {
                "kind": "tab",
                "index": -1,
                "pos_twips": _new_twips,
                "align": "left",
                "torn_off": False
              }  # Place and drag new Left tab stop.
            _widget.queue_draw()
            _result = True
    return _result

  def _on_ruler_release(self, _widget, _event):
    #  Commit the dragged indent marker or placed/moved/torn-off tab stop to selected paragraphs on release.
    _result = False  # Initialize single-exit return value.
    _drag_state = getattr(self, "_ruler_drag", None)  # Inspect active ruler drag state.
    if _drag_state is not None and _event.button == 1:
      self._ruler_drag = None  # Clear active drag state on button release.
      _start_pos, _end_pos = self._get_model_selection()  # Fetch active paragraph selection bounds.
      _first_para = min(_start_pos[0], _end_pos[0])  # First selected paragraph index.
      _last_para = max(_start_pos[0], _end_pos[0])  # Last selected paragraph index.
      if _drag_state.get("kind") == "indent":
        _marker_kind = _drag_state.get("marker", "")  # Identify dragged indent marker.
        _new_left = int(_drag_state["left_twips"])
        _new_first = int(_drag_state["first_twips"])
        _new_right = int(_drag_state["right_twips"])
        _changed = False  # Track whether any selected paragraph indentation actually changed.
        _para_idx = _first_para
        while _para_idx <= _last_para:
          _para = self._model.paragraphs[_para_idx]
          if _marker_kind in ("left", "hanging") and (_para.left_indent != _new_left or _para.first_indent != _new_first):
            if not _changed:
              self._model._push_undo(_start_pos)  # Snapshot document before modifying indentation.
              _changed = True
            _min_left = -720 if _para.list_style != "none" else 0
            _para.left_indent = max(_min_left, _new_left)  # Update left indent in twips.
            _para.first_indent = _new_first  # Update first_indent (unchanged for left, counter-adjusted for hanging).
          elif _marker_kind == "first" and _para.first_indent != _new_first:
            if not _changed:
              self._model._push_undo(_start_pos)
              _changed = True
            _para.first_indent = _new_first  # Update first-line indent offset independently.
          elif _marker_kind == "right" and getattr(_para, "right_indent", 0) != _new_right:
            if not _changed:
              self._model._push_undo(_start_pos)
              _changed = True
            _para.right_indent = max(0, _new_right)  # Update right indent in twips.
          _para_idx += 1
        if _changed:
          self._model.modified = True
          self._sync_view_from_model(_start_pos, _end_pos)
        else:
          _widget.queue_draw()
      else:
        _para_idx = max(0, min(_start_pos[0], len(self._model.paragraphs) - 1))
        _stops = list(getattr(self._model.paragraphs[_para_idx], "tab_stops", []))
        _orig_idx = _drag_state.get("index", -1)
        if 0 <= _orig_idx < len(_stops):
          _stops.pop(_orig_idx)
        if not _drag_state.get("torn_off", False):
          _new_pos = _drag_state["pos_twips"]
          _stops = [(_p, _a) for (_p, _a) in _stops if _p != _new_pos]
          _stops.append((_new_pos, _drag_state["align"]))
        self._model._push_undo(_start_pos)
        self._model._apply_paragraph_style(_start_pos[0], _end_pos[0], _tab_stops=_stops)
        self._sync_view_from_model(_start_pos, _end_pos)
      _result = True
    return _result

  def _on_save(self, _widget):
    # Save directly to _current_file if known, otherwise fall back to Save As.
    if self._current_file:
      _result = self._save_to_path(self._current_file)
    else:
      _result = self._on_save_as(_widget)
    return _result

  def _on_save_as(self, _widget):
    # Prompt for a destination path, selecting Rich Text for new/.rtf files or All Files otherwise.
    _saved = False  # Track whether the document was written to disk.
    _dialog = Gtk.FileChooserDialog(title="Save As", parent=self, action=Gtk.FileChooserAction.SAVE)
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_SAVE, Gtk.ResponseType.OK)
    _dialog.set_do_overwrite_confirmation(True)  # Prompt before overwriting an existing file.
    _rtf_filter, _all_filter = self._add_file_filters(_dialog)
    _is_rtf_target = (
      self._current_file is None or self._current_file.lower().endswith(".rtf")
    )  # Treat untitled documents and existing .rtf files as Rich Text targets.
    if _is_rtf_target:
      _dialog.set_filter(_rtf_filter)  # Select Rich Text (*.rtf) in the file type dropdown.
    else:
      _dialog.set_filter(_all_filter)  # Select All Files (*) when saving an opened non-RTF file.
    if self._current_file:
      _dialog.set_filename(self._current_file)  # Pre-select the current path and folder.
    else:
      _dialog.set_current_name("document.rtf")  # Default filename for a new untitled document.
    if _dialog.run() == Gtk.ResponseType.OK:
      _chosen_path = _dialog.get_filename()
      if _chosen_path and _dialog.get_filter() == _rtf_filter and "." not in os.path.basename(_chosen_path):
        _chosen_path = _chosen_path + ".rtf"  # Append .rtf when Rich Text is active and no extension was typed.
      if _chosen_path:
        _saved = self._save_to_path(_chosen_path)
    _dialog.destroy()
    _result = _saved
    return _result

  def _on_window_delete(self, _widget, _event):
    # Intercept window close button and abort quit if user cancels unsaved-changes prompt.
    if self._confirm_discard():
      Gtk.main_quit()
      _result = False
    else:
      _result = True
    return _result

  def _on_quit(self, _widget):
    # Handle File -> Exit menu activation.
    if self._confirm_discard():
      Gtk.main_quit()

  def _serialize_rtf(self):
    #  Serialize the document model into dual-mode RTF 1.5+ compatible with WordPad, LibreOffice, and AbiWord.
    _fonts = [self._model.default_font]
    _colors = []
    _style_id_map = {}
    for _style_name, _style_props in self._model.styles:
      _style_id_map[_style_name] = int(_style_props.get("style_id", 0))

    def _register_font(_font_name):
      #  Return the index of _font_name in _fonts, appending it if not yet registered.
      _idx = 0
      _found = False
      while _idx < len(_fonts) and not _found:
        if _fonts[_idx] == _font_name:
          _found = True
        else:
          _idx += 1
      if not _found:
        _fonts.append(_font_name)
        _idx = len(_fonts) - 1
      return _idx

    def _register_color(_rgba):
      #  Return the 1-based colour table index for _rgba, or 0 for automatic default colour.
      if _rgba is None:
        _result = 0
      else:
        _rgb_tuple = (
          int(round(_rgba[0] * 255.0)),
          int(round(_rgba[1] * 255.0)),
          int(round(_rgba[2] * 255.0))
        )
        _idx = 0
        _found = False
        while _idx < len(_colors) and not _found:
          if _colors[_idx] == _rgb_tuple:
            _found = True
          else:
            _idx += 1
        if not _found:
          _colors.append(_rgb_tuple)
          _idx = len(_colors) - 1
        _result = _idx + 1
      return _result

    _stylesheet_tbl = self._build_rtf_stylesheet(_register_font, _register_color)
    _list_tables_tbl, _para_to_ls = self._build_rtf_list_tables(_register_font, _register_color)
    _body_lines = []
    for _para_idx, _para in enumerate(self._model.paragraphs):
      _para_parts = ["\\pard"]
      _para_style = getattr(_para, "style_name", None)
      if _para_style in _style_id_map:
        _para_parts.append("\\s" + format(_style_id_map[_para_style], "d"))
      if _para.extra_rtf:
        _para_parts.append(_para.extra_rtf)
      _para_parts.append({"left": "\\ql", "center": "\\qc", "right": "\\qr", "justify": "\\qj"}.get(_para.align, "\\ql"))
      if _para.list_style != "none":
        _ls_id = _para_to_ls.get(_para_idx, 0)
        if _ls_id > 0:
          _para_parts.append("\\ls" + format(_ls_id, "d") + "\\ilvl0")
        _numbering_tag = {
          "bullet": "\\pnlvlblt", "dec": "\\pnlvlbody\\pndec",
          "lcltr": "\\pnlvlbody\\pnlcltr", "ucltr": "\\pnlvlbody\\pnucltr",
          "lcrm": "\\pnlvlbody\\pnlcrm", "ucrm": "\\pnlvlbody\\pnucrm"
        }.get(_para.list_style, "\\pnlvlbody\\pndec")
        if _para.list_style == "bullet":
          _numbering_body = _numbering_tag
          _pntext_label = "\\'b7\\tab"
        else:
          _seq_num = self._model._get_list_number(_para_idx)
          _numbering_body = _numbering_tag + "\\pnstart" + format(max(1, int(_seq_num)), "d")
          _pntext_label = self._escape_rtf_text(self._model._format_list_marker(_para_idx).rstrip(u"\t")) + "\\tab"
        _marker_style = getattr(_para, "list_marker_style", None)
        if _marker_style is not None:
          _num_font_idx = _register_font(_marker_style.font)
          _num_color_idx = _register_color(_marker_style.rgba)
          _num_half_pts = int(round(_marker_style.size * 2.0))
          _numbering_body += "\\pnf" + format(_num_font_idx, "d") + "\\pnfs" + format(_num_half_pts, "d")
          if _marker_style.bold:
            _numbering_body += "\\pnb"
          if _marker_style.italic:
            _numbering_body += "\\pni"
          if _num_color_idx > 0:
            _numbering_body += "\\pncf" + format(_num_color_idx, "d")
        _para_parts.append("{\\*\\pn" + _numbering_body + "}{\\pntext " + _pntext_label + "}")
        _para_parts.append("\\li" + format(int(_para.left_indent + 720), "d"))
        _para_parts.append("\\fi" + format(int(_para.first_indent - 360), "d"))
      else:
        if _para.left_indent > 0:
          _para_parts.append("\\li" + format(int(_para.left_indent), "d"))
        if _para.first_indent != 0:
          _para_parts.append("\\fi" + format(int(_para.first_indent), "d"))
      if getattr(_para, "right_indent", 0) > 0:
        _para_parts.append("\\ri" + format(int(_para.right_indent), "d"))
      if getattr(_para, "space_before", 0) > 0:
        _para_parts.append("\\sb" + format(int(_para.space_before), "d"))
      if getattr(_para, "space_after", 0) > 0:
        _para_parts.append("\\sa" + format(int(_para.space_after), "d"))
      if getattr(_para, "line_spacing", 240) > 240:
        _para_parts.append("\\sl" + format(int(_para.line_spacing), "d") + "\\slmult1")
      if getattr(_para, "page_break_before", False):
        _para_parts.append("\\pagebb")
      if getattr(_para, "keep", False):
        _para_parts.append("\\keep")
      if getattr(_para, "keep_next", False):
        _para_parts.append("\\keepn")
      for _stop_twips, _stop_align in getattr(_para, "tab_stops", []):
        _t_tag = {"center": "\\tqc", "right": "\\tqr", "decimal": "\\tqdec"}.get(_stop_align, "")
        _para_parts.append(_t_tag + "\\tx" + format(int(_stop_twips), "d"))
      _runs = _para.runs if len(_para.runs) > 0 else [self._model._style_at(_para_idx, 0)]
      for _run in _runs:
        _font_idx = _register_font(_run.font)
        _color_idx = _register_color(_run.rgba)
        _half_pts = int(round(_run.size * 2.0))
        _run_ctrl = "\\plain\\f" + format(_font_idx, "d") + "\\fs" + format(_half_pts, "d")
        if _run.extra_rtf:
          _run_ctrl += _run.extra_rtf
        if _run.bold:
          _run_ctrl += "\\b"
        if _run.italic:
          _run_ctrl += "\\i"
        if _run.underline:
          _run_ctrl += "\\ul"
        if getattr(_run, "strike", False):
          _run_ctrl += "\\strike"
        if getattr(_run, "hidden", False):
          _run_ctrl += "\\v"
        if getattr(_run, "script", "normal") == "super":
          _run_ctrl += "\\super"
        elif getattr(_run, "script", "normal") == "sub":
          _run_ctrl += "\\sub"
        if _color_idx > 0:
          _run_ctrl += "\\cf" + format(_color_idx, "d")
        _para_parts.append("{" + _run_ctrl + " " + self._escape_rtf_text(_run.text) + "}")
      _para_parts.append("\\par")
      _body_lines.append("".join(_para_parts))
    _font_tbl = self._build_rtf_font_table(_fonts)
    _color_entries = [";"]
    for _r, _g, _b in _colors:
      _color_entries.append("\\red" + format(_r, "d") + "\\green" + format(_g, "d") + "\\blue" + format(_b, "d") + ";")
    _color_tbl = "{\\colortbl" + "".join(_color_entries) + "}"
    _geom_tags = (
      "\\paperw" + format(int(self._model.paper_width), "d") + "\\paperh" + format(int(self._model.paper_height), "d") +
      "\\margl" + format(int(self._model.margin_left), "d") + "\\margr" + format(int(self._model.margin_right), "d") +
      "\\margt" + format(int(self._model.margin_top), "d") + "\\margb" + format(int(self._model.margin_bottom), "d")
    )
    if int(self._model.paper_width) > int(self._model.paper_height):
      _geom_tags += "\\lndscpsxn"
    _view_tag = "" if "\\viewkind" in self._model.extra_header_rtf else "\\viewkind1"
    _header = (
      "{\\rtf1\\ansi\\ansicpg1252\\deff0" + _font_tbl + _color_tbl + _stylesheet_tbl + _list_tables_tbl
      + self._model.extra_header_rtf + _geom_tags + _view_tag + "\n"
    )
    _result = _header + "\n".join(_body_lines) + "\n}"
    return _result

  def _parse_rtf_color_table(self, _group_body):
    # Extract \redR\greenG\blueB; entries from an RTF \colortbl group into a 1-based dict.
    _color_map = {}
    _body = re.sub(r"^\\colortbl\s*", "", _group_body.lstrip())
    _entries = _body.split(";")  # Split colour table on semicolons (entry 0 is auto colour).
    for _idx, _entry in enumerate(_entries):
      if _idx > 0 and _entry.strip():
        _red_m = re.search(r"\\red(\d+)", _entry)
        _green_m = re.search(r"\\green(\d+)", _entry)
        _blue_m = re.search(r"\\blue(\d+)", _entry)
        if _red_m and _green_m and _blue_m:
          _color_map[_idx] = (
            min(255, int(_red_m.group(1))) / 255.0,
            min(255, int(_green_m.group(1))) / 255.0,
            min(255, int(_blue_m.group(1))) / 255.0,
            1.0
          )
    _result = _color_map
    return _result

  def _parse_rtf_font_table(self, _group_body):
    # Extract {\fN ... Name;} entries from an RTF \fonttbl group into a dict.
    _font_map = {}
    _pos = 0
    _length = len(_group_body)
    while _pos < _length:
      if _group_body[_pos] == "{":
        _entry = self._extract_rtf_group(_group_body, _pos)  # Read balanced font entry subgroup.
        _pos += len(_entry) + 2
        _match = re.search(r"\\f(\d+)", _entry)
        if _match:
          _f_idx = int(_match.group(1))
          _name = re.sub(r"\\[a-zA-Z]+-?\d* ?", "", _entry).replace(";", "").strip()  # Strip control words.
          if _name:
            _font_map[_f_idx] = _name
      else:
        _pos += 1
    _result = _font_map
    return _result

  def _parse_rtf_list_tables(self, _list_table_body, _override_table_body, _font_map, _color_map):
    #  Parse RTF listtable and listoverridetable groups into an ls_id -> (list_style, list_start, marker_style) dict.
    _nfc_to_style = {
      0: "dec",
      1: "ucrm",
      2: "lcrm",
      3: "ucltr",
      4: "lcltr",
      23: "bullet"
    }
    _lists_by_id = {}
    _pos = 0
    _length = len(_list_table_body)
    while _pos < _length:
      if _list_table_body[_pos] == "{":
        _entry = self._extract_rtf_group(_list_table_body, _pos)
        _pos += len(_entry) + 2
        if _entry.lstrip().startswith("\\list"):
          _id_match = re.search(r"\\listid(-?\d+)", _entry)
          if _id_match:
            _list_id = int(_id_match.group(1))
            _lvl_pos = _entry.find("\\listlevel")
            _lvl_scope = _entry[_lvl_pos:] if _lvl_pos >= 0 else _entry
            _nfc_match = re.search(r"\\levelnfc(\d+)", _lvl_scope)
            _nfc_val = int(_nfc_match.group(1)) if _nfc_match else 0
            _style_code = _nfc_to_style.get(_nfc_val, "dec")
            _start_match = re.search(r"\\levelstartat(\d+)", _lvl_scope)
            _start_val = max(1, int(_start_match.group(1))) if _start_match else 1
            _f_m = re.search(r"\\f(\d+)", _lvl_scope)
            _fs_m = re.search(r"\\fs(\d+)", _lvl_scope)
            _b_m = re.search(r"\\b(?![0a-zA-Z\d])", _lvl_scope)
            _i_m = re.search(r"\\i(?![0a-zA-Z\d])", _lvl_scope)
            _cf_m = re.search(r"\\cf(\d+)", _lvl_scope)
            _has_nondefault_font = (_f_m is not None and int(_f_m.group(1)) != 0)
            if (_has_nondefault_font or _fs_m or _b_m or _i_m or _cf_m) and _style_code != "bullet":
              _f_name = _font_map.get(int(_f_m.group(1)), self._model.default_font) if _f_m else self._model.default_font
              _f_size = max(1.0, int(_fs_m.group(1)) / 2.0) if _fs_m else self._model.default_size
              _rgba = _color_map.get(int(_cf_m.group(1)), None) if _cf_m else None
              _marker_style = _text_run(u"", _f_name, _f_size, bool(_b_m), bool(_i_m), False, _rgba)
            else:
              _marker_style = None
            _lists_by_id[_list_id] = (_style_code, _start_val, _marker_style)
      else:
        _pos += 1

    _ls_map = {}
    _pos = 0
    _ov_len = len(_override_table_body)
    while _pos < _ov_len:
      if _override_table_body[_pos] == "{":
        _ov_entry = self._extract_rtf_group(_override_table_body, _pos)
        _pos += len(_ov_entry) + 2
        _lid_m = re.search(r"\\listid(-?\d+)", _ov_entry)
        _ls_m = re.search(r"\\ls(\d+)", _ov_entry)
        if _lid_m and _ls_m:
          _lid = int(_lid_m.group(1))
          _ls_id = int(_ls_m.group(1))
          if _lid in _lists_by_id:
            _ls_map[_ls_id] = _lists_by_id[_lid]
      else:
        _pos += 1
    _result = _ls_map
    return _result

  def _parse_rtf_numbering_group(self, _group_body, _font_map=None, _color_map=None):
    # Extract (list_style, list_start, list_marker_style) from an RTF \pn or \*\pn group.
    if re.search(r"\\pnlvlcont\b", _group_body):
      _result = (None, 1, None)  # Mark unnumbered continuation paragraph.
    else:
      _lower_body = _group_body.lower()
      _style = "dec"  # Default to decimal numbering unless overridden below.
      if (
        re.search(r"\\pnlvlblt\b", _lower_body)
        or re.search(r"\\pnlvl11\b", _lower_body)
        or "\\pntxtb\\'b7" in _lower_body
        or "\\pntxtb\\u8226" in _lower_body
        or "\\pntxtb " in _lower_body
      ):
        _style = "bullet"  # Recognize \pnlvlblt as well as WordPad's \pnlvl11 and \pntxtb bullet markers.
      elif re.search(r"\\pnlcltr\b", _lower_body):
        _style = "lcltr"
      elif re.search(r"\\pnucltr\b", _lower_body):
        _style = "ucltr"
      elif re.search(r"\\pnlcrm\b", _lower_body):
        _style = "lcrm"
      elif re.search(r"\\pnucrm\b", _lower_body):
        _style = "ucrm"
      elif re.search(r"\\pndec\b", _lower_body):
        _style = "dec"
      _start_match = re.search(r"\\pnstart(\d+)", _lower_body)  # Read optional starting sequence number.
      _start = max(1, int(_start_match.group(1))) if _start_match else 1

      # Parse optional explicit marker character formatting (\pnfN, \pnfsN, \pnb, \pni, \pncfN).
      _numbering_font_m = re.search(r"\\pnf(\d+)", _group_body)
      _numbering_size_m = re.search(r"\\pnfs(\d+)", _group_body)
      _numbering_bold_m = re.search(r"\\pnb(?![0a-zA-Z\d])", _group_body)
      _numbering_italic_m = re.search(r"\\pni(?![0a-zA-Z\d])", _group_body)
      _numbering_color_m = re.search(r"\\pncf(\d+)", _group_body)
      if _numbering_font_m or _numbering_size_m or _numbering_bold_m or _numbering_italic_m or _numbering_color_m:
        _f_name = (
          _font_map.get(int(_numbering_font_m.group(1)), self._model.default_font)
          if (_numbering_font_m and _font_map is not None)
          else self._model.default_font
        )
        _f_size = (
          max(1.0, int(_numbering_size_m.group(1)) / 2.0)
          if _numbering_size_m
          else self._model.default_size
        )
        _rgba = (
          _color_map.get(int(_numbering_color_m.group(1)), None)
          if (_numbering_color_m and _color_map is not None)
          else None
        )
        _marker_style = _text_run(
          u"", _f_name, _f_size, bool(_numbering_bold_m), bool(_numbering_italic_m), False, _rgba
        )
      else:
        _marker_style = None

      _result = (_style, _start, _marker_style)
    return _result

  def _parse_rtf_stylesheet(self, _group_body, _font_map, _color_map):
    # Parse {\stylesheet ...} into an int-to-style_name map and merge unknown styles with \snextN support.
    def _decode_style_name(_raw_entry):
      # Decode \'hh hex and \uN Unicode escapes while stripping control words and nested groups.
      _clean_entry = re.sub(r"\{[^{}]*\}", "", _raw_entry)  # Remove nested subgroups such as {\*\pn ...}.
      _chars = []
      _idx = 0
      _end = len(_clean_entry)
      _skip = 0
      while _idx < _end:
        _ch = _clean_entry[_idx]
        if _ch == "\\":
          _idx += 1
          if _idx < _end:
            _nxt = _clean_entry[_idx]
            if _nxt in ("\\", "{", "}"):
              if _skip > 0:
                _skip -= 1
              else:
                _chars.append(_nxt)
              _idx += 1
            elif _nxt == "'" and _idx + 2 < _end:
              _hex = _clean_entry[_idx + 1:_idx + 3]
              try:
                _byte_val = int(_hex, 16)
                _decoded = bytes([_byte_val]).decode("cp1252") if str is not bytes else chr(_byte_val).decode("cp1252")
                if _skip > 0:
                  _skip -= 1
                else:
                  _chars.append(_decoded)
              except Exception:
                pass
              _idx += 3
            elif _nxt.isalpha():
              _w_start = _idx
              while _idx < _end and _clean_entry[_idx].isalpha():
                _idx += 1
              _word = _clean_entry[_w_start:_idx]
              _p_start = _idx
              if _idx < _end and _clean_entry[_idx] == "-":
                _idx += 1
              while _idx < _end and _clean_entry[_idx].isdigit():
                _idx += 1
              _param = _clean_entry[_p_start:_idx] if _idx > _p_start else None
              if _idx < _end and _clean_entry[_idx] == " ":
                _idx += 1
              if _word == "u" and _param is not None:
                _code = int(_param)
                if _code < 0:
                  _code += 65536
                if 0 <= _code <= sys.maxunicode and not (0xD800 <= _code <= 0xDFFF):
                  _chars.append(_unichr(_code))  # Decode valid Unicode scalar value.
                else:
                  _chars.append(u"\ufffd")  # Replace out-of-range or surrogate code points safely.
                _skip = 1
            else:
              _idx += 1
        elif _ch in ("\r", "\n", ";"):
          _idx += 1
        else:
          if _skip > 0:
            _skip -= 1
          else:
            _chars.append(_ch)
          _idx += 1
      _decoded_name = u"".join(_chars).strip()
      return _decoded_name

    _known_by_lower = {}
    _max_style_id = -1
    for _entry_name, _entry_props in self._model.styles:
      _known_by_lower[_entry_name.lower()] = _entry_name  # Index existing styles case-insensitively.
      _entry_id = int(_entry_props.get("style_id", 0))
      if _entry_id > _max_style_id:
        _max_style_id = _entry_id  # Track highest assigned style_id to prevent collisions.
    _style_map = {}
    _pending_entries = []
    _pos = 0
    _length = len(_group_body)
    while _pos < _length:
      if _group_body[_pos] == "{":
        _entry = self._extract_rtf_group(_group_body, _pos)  # Extract balanced {\sN ... Name;} group.
        _pos += len(_entry) + 2
        _match = re.search(r"\\s(\d+)", _entry)
        if _match:
          _s_idx = int(_match.group(1))
          _name = _decode_style_name(_entry)
          if _name:
            _canonical = _known_by_lower.get(_name.lower(), None)
            if _canonical is not None:
              _style_map[_s_idx] = _canonical  # Map external ID to existing style name.
            else:
              _max_style_id += 1
              _known_by_lower[_name.lower()] = _name  # Reserve name before parsing \snextN targets.
              _style_map[_s_idx] = _name
              _pending_entries.append((_name, _entry, _max_style_id))
      else:
        _pos += 1
    for _name, _entry, _assigned_id in _pending_entries:
      _props = self._parse_rtf_style_props(_entry, _assigned_id, _font_map, _color_map, _style_map)
      self._model.styles.append((_name, _props))  # Append reconstructed external style to active styles.
    _result = _style_map
    return _result

  def _parse_rtf_style_props(self, _entry, _style_id, _font_map, _color_map, _style_map=None):
    # Reconstruct a style property dictionary from a raw RTF {\sN ... Name;} stylesheet entry.
    _align = "left"  # Default paragraph justification when no explicit \qc/\qr/\qj tag is present.
    if re.search(r"\\qc\b", _entry):
      _align = "center"  # Center-aligned paragraph style.
    elif re.search(r"\\qr\b", _entry):
      _align = "right"  # Right-aligned paragraph style.
    elif re.search(r"\\qj\b", _entry):
      _align = "justify"  # Full-justified paragraph style.

    def _read_twips(_pattern, _default_val):
      # Extract the first signed integer parameter matching _pattern, or return _default_val.
      _match = re.search(_pattern, _entry)  # Search stylesheet entry for the requested RTF control word.
      _val = int(_match.group(1)) if _match else _default_val  # Convert matched parameter or use fallback.
      return _val

    def _tab_stop_key(_tab_entry):
      # Return the twip offset of a (position_twips, align) tab stop tuple for sorting.
      _offset = _tab_entry[0]  # Extract horizontal twip offset from tab stop tuple.
      return _offset

    _based_match = re.search(r"\\sbasedon(\d+)", _entry)  # Locate optional RTF \sbasedonN parent style reference.
    _based_on_name = None  # Default parent style to None when \sbasedonN is absent or unmapped.
    if _based_match and _style_map is not None:
      _based_on_name = _style_map.get(int(_based_match.group(1)), None)  # Resolve parent style ID to style name.

    _snext_match = re.search(r"\\snext(\d+)", _entry)  # Locate optional RTF \snextN following-style reference.
    _next_style_name = DEFAULT_STYLE  # Default following style to Normal when \snextN is omitted.
    if _snext_match and _style_map is not None:
      _next_style_name = _style_map.get(int(_snext_match.group(1)), DEFAULT_STYLE)  # Resolve next style ID.

    _lower_entry = _entry.lower()  # Normalize entry text for case-insensitive list tag checks.
    _list_style = "none"  # Detect bulleted or numbered list style encoded in the stylesheet entry.
    if re.search(r"\\pnlvlblt\b", _lower_entry) or re.search(r"\\pnlvl11\b", _lower_entry):
      _list_style = "bullet"  # Bullet list style.
    elif re.search(r"\\pnlcltr\b", _lower_entry):
      _list_style = "lcltr"  # Lowercase alphabetic list style.
    elif re.search(r"\\pnucltr\b", _lower_entry):
      _list_style = "ucltr"  # Uppercase alphabetic list style.
    elif re.search(r"\\pnlcrm\b", _lower_entry):
      _list_style = "lcrm"  # Lowercase Roman numeral list style.
    elif re.search(r"\\pnucrm\b", _lower_entry):
      _list_style = "ucrm"  # Uppercase Roman numeral list style.
    elif re.search(r"\\pndec\b", _lower_entry) or re.search(r"\\pnlvlbody\b", _lower_entry):
      _list_style = "dec"  # Decimal numbered list style.

    _font_match = re.search(r"\\f(\d+)", _entry)  # Locate optional font table index \fN in style definition.
    _font_name = (
      _font_map.get(int(_font_match.group(1)), self._model.default_font)
      if _font_match
      else self._model.default_font
    )  # Resolve font family name from \fonttbl or fall back to document default.
    _size_match = re.search(r"\\fs(\d+)", _entry)  # Locate optional half-point font size \fsN.
    _font_size = (
      max(1.0, int(_size_match.group(1)) / 2.0)
      if _size_match
      else self._model.default_size
    )  # Convert RTF half-points to point size or use document default.
    _color_match = re.search(r"\\cf(\d+)", _entry)  # Locate optional colour table index \cfN.
    _rgba = (
      _color_map.get(int(_color_match.group(1)), None)
      if _color_match
      else None
    )  # Resolve RGBA colour tuple from \colortbl or use automatic default colour.

    _tab_stops = []  # Parse \tqc / \tqr / \tqdec modifiers paired with each \txN stop in order.
    _pending_tab_align = "left"  # Default tab alignment to left until a modifier tag appears.
    for _tok in re.finditer(r"\\(tqc|tqr|tqdec|tx)(\d*)\b", _entry):
      _kw = _tok.group(1)  # Extract matched tab alignment or position keyword.
      if _kw in ("tqc", "tqr", "tqdec"):
        _pending_tab_align = {"tqc": "center", "tqr": "right", "tqdec": "decimal"}[_kw]  # Queue alignment.
      elif _kw == "tx" and _tok.group(2):
        _tab_stops.append((max(0, int(_tok.group(2))), _pending_tab_align))  # Record (twips, align) stop.
        _pending_tab_align = "left"  # Reset pending alignment for subsequent stops.
    _tab_stops.sort(key=_tab_stop_key)  # Order custom tab stops ascending by horizontal offset.

    _raw_left = _read_twips(r"\\li(-?\d+)", 0)  # Read raw RTF left indentation in twips.
    _raw_first = _read_twips(r"\\fi(-?\d+)", 0)  # Read raw RTF first-line indentation in twips.
    if _list_style != "none":
      _left_indent = max(-720, _raw_left - 720)  # Reverse +720-twip RTF list margin offset.
      _first_indent = _raw_first + 360  # Reverse -360-twip RTF hanging list indent offset.
    else:
      _left_indent = max(0, _raw_left)  # Clamp non-list left indent to non-negative twips.
      _first_indent = _raw_first  # Keep signed first-line indent offset for non-list paragraphs.

    _result = {
      "style_id": int(_style_id),  # Numeric RTF \sN stylesheet identifier.
      "next_style": _next_style_name,  # Name of style applied to subsequent paragraph on Enter.
      "based_on": _based_on_name,  # Name of parent style from \sbasedonN, or None.
      "align": _align,  # Paragraph justification mode.
      "left_indent": _left_indent,  # Internal left indent in twips.
      "first_indent": _first_indent,  # Internal first-line indent offset in twips.
      "right_indent": max(0, _read_twips(r"\\ri(\d+)", 0)),  # Right indent in twips.
      "space_before": max(0, _read_twips(r"\\sb(\d+)", 0)),  # Spacing above paragraph in twips.
      "space_after": max(0, _read_twips(r"\\sa(\d+)", 0)),  # Spacing below paragraph in twips.
      "line_spacing": max(240, abs(_read_twips(r"\\sl(-?\d+)", 240))),  # Line spacing in 240ths of a line.
      "page_break_before": bool(re.search(r"\\pagebb(?![0\d])", _entry)),  # Page-break-before flag (\pagebb).
      "keep_next": bool(re.search(r"\\keepn(?![0\d])", _entry)),  # Keep-with-next pagination flag.
      "list_style": _list_style,  # Bullet or numbering style code.
      "tab_stops": _tab_stops,  # Sorted list of (position_twips, align) tuples.
      "font": _font_name,  # Font family name.
      "size": _font_size,  # Font size in points.
      "bold": bool(re.search(r"\\b(?![0a-zA-Z\d])", _entry)),  # Bold font weight flag.
      "italic": bool(re.search(r"\\i(?![0a-zA-Z\d])", _entry)),  # Italic slant flag.
      "underline": bool(re.search(r"\\ul(?![0a-zA-Z\d])", _entry)),  # Single underline flag.
      "strike": bool(re.search(r"\\strike(?![0a-zA-Z\d])", _entry)),  # Strikethrough flag.
      "rgba": _rgba  # Normalized RGBA foreground colour tuple, or None.
    }
    return _result

  def _infer_list_from_number_text(self, _group_body):
    # Infer (list_style, list_start) from a fallback {\pntext ...} group (None if empty).
    _clean = re.sub(r"\\[a-zA-Z]+-?\d* ?", "", _group_body).replace("{", "").replace("}", "").strip()
    _clean = _clean.rstrip(".)").strip()
    if not _clean:
      _result = (None, 1)
    elif _clean.isdigit():
      _result = ("dec", max(1, int(_clean)))
    elif re.match(r"^[ivxlcdm]+$", _clean):
      _result = ("lcrm", 1)
    elif re.match(r"^[IVXLCDM]+$", _clean):
      _result = ("ucrm", 1)
    elif re.match(r"^[a-z]+$", _clean):
      _result = ("lcltr", max(1, ord(_clean[0]) - ord("a") + 1))
    elif re.match(r"^[A-Z]+$", _clean):
      _result = ("ucltr", max(1, ord(_clean[0]) - ord("A") + 1))
    else:
      _result = ("bullet", 1)  # Treat any non-alphanumeric symbol in \pntext as a bullet.
    return _result

  def _load_file(self, _path):
    # Load an RTF or UTF-8 plain-text file into self._model and sync the view.
    _loaded = False
    try:
      with open(_path, "rb") as _file_handle:
        _raw = _file_handle.read()  # Read raw file bytes from disk.
      if _raw.lstrip().startswith(b"{\\rtf"):
        self._deserialize_rtf(_raw)  # Parse RTF document and merge its stylesheet into self._model.styles.
      else:
        self._model._clear()  # Reset model and default styles before loading plain text.
        self._model._insert_text(0, 0, _raw.decode("utf-8", errors="replace"))  # Insert decoded UTF-8 text.
        self._model.modified = False  # Mark freshly loaded plain-text file as unmodified.
      self._current_file = _path  # Record active file path on window.
      _loaded = True
    except (OSError, IOError) as _err:
      self._current_file = None  # Fall back to Untitled if the existing file cannot be read.
      _dialog = Gtk.MessageDialog(
        transient_for=self,
        modal=True,
        message_type=Gtk.MessageType.ERROR,
        buttons=Gtk.ButtonsType.OK,
        text='Could not open "' + os.path.basename(_path) + '"'
      )
      _dialog.format_secondary_text(_err.strerror if getattr(_err, "strerror", None) else "Unable to read file.")
      _dialog.run()
      _dialog.destroy()
    self._rebuild_style_combo()  # Refresh style dropdown with any styles loaded from the document.
    self._sync_view_from_model((0, 0), (0, 0))  # Render loaded document and sync toolbar state.
    self._textview.grab_focus()  # Return keyboard focus to the text editor.
    _result = _loaded
    return _result

  def _rtf_font_family_tags(self, _font_name):
    # Return RTF family and pitch control words (e.g. '\\fmodern\\fprq1') for Windows fallback compatibility.
    _lower_name = _font_name.strip().lower()
    _is_mono = False
    _pango_ctx = self._textview.get_pango_context()
    _families = _pango_ctx.list_families()
    _idx = 0
    _found_family = False
    while _idx < len(_families) and not _found_family:
      if _families[_idx].get_name().lower() == _lower_name:
        _is_mono = bool(_families[_idx].is_monospace())
        _found_family = True
      _idx += 1
    if _is_mono or "mono" in _lower_name or "courier" in _lower_name or "console" in _lower_name or "terminal" in _lower_name or "fixed" in _lower_name:
      _result = "\\fmodern\\fprq1"
    elif "serif" in _lower_name and "sans" not in _lower_name:
      _result = "\\froman\\fprq2"
    elif "times" in _lower_name or "georgia" in _lower_name or "garamond" in _lower_name or "palatino" in _lower_name or "cambria" in _lower_name or "caladea" in _lower_name or "book" in _lower_name:
      _result = "\\froman\\fprq2"
    elif "script" in _lower_name or "cursive" in _lower_name or "comic" in _lower_name or "brush" in _lower_name:
      _result = "\\fscript\\fprq2"
    elif "sans" in _lower_name or "arial" in _lower_name or "helvetica" in _lower_name or "verdana" in _lower_name or "tahoma" in _lower_name or "calibri" in _lower_name or "carlito" in _lower_name or "segoe" in _lower_name or "cantarell" in _lower_name or "ubuntu" in _lower_name:
      _result = "\\fswiss\\fprq2"
    else:
      _result = "\\fnil\\fprq0"
    return _result

  def _ruler_geometry(self, _widget):
    # Compute pixel coordinates for the sheet, printable margins, and active paragraph on the ruler bar.
    _pixels_per_twip = 96.0 / 1440.0
    _sheet_width = round(float(self._model.paper_width) * _pixels_per_twip)
    _left_margin_px = round(float(self._model.margin_left) * _pixels_per_twip)
    _right_margin_px = round(float(self._model.margin_right) * _pixels_per_twip)
    _sheet_left = 36.0
    if getattr(self, "_textview", None) is not None and self._textview.get_realized():
      _coords = self._textview.translate_coordinates(_widget, 0, 0)
      if _coords is not None:
        _sheet_left = float(_coords[0])
    _printable_start = _sheet_left + _left_margin_px
    _printable_end = max(_printable_start, _sheet_left + _sheet_width - _right_margin_px)
    _start_pos, _end_pos = self._get_model_selection()
    _para_idx = max(0, min(_start_pos[0], len(self._model.paragraphs) - 1))
    _active_para = self._model.paragraphs[_para_idx]
    _result = (_sheet_left, _sheet_width, _printable_start, _printable_end, _active_para)
    return _result

  def _ruler_pixels_to_twips(self, _x_px, _printable_start, _snap=True):
    # Convert a ruler widget X pixel coordinate into twips measured from the left printable margin.
    _twips_per_px = 1440.0 / 96.0
    _max_twips = int(max(0, self._model.paper_width - self._model.margin_left - self._model.margin_right))
    _raw_twips = int(round((float(_x_px) - float(_printable_start)) * _twips_per_px))
    if _snap:
      _raw_twips = int(round(float(_raw_twips) / 90.0)) * 90
    _result = max(0, min(_max_twips, _raw_twips))
    return _result

  def _save_to_path(self, _path):
    # Write the document model to disk as RTF or UTF-8 plain text and return True on success.
    if _path.lower().endswith(".rtf"):
      _data = self._serialize_rtf()
    else:
      _data = u"\n".join(_para._plain_text() for _para in self._model.paragraphs)
    _bytes = _data.encode("utf-8") if isinstance(_data, _unicode) else _data
    with open(_path, "wb") as _file_handle:
      _file_handle.write(_bytes)
    self._current_file = _path
    self._model.modified = False
    self._update_title()
    _result = True
    return _result

def _install_glib_log_filters():
  # Suppress known GLib log noise from Avahi print discovery and Enchant empty-span checks.
  def _log_handler(_domain, _level, _message, _user_data):
    # Filter only the known benign Avahi D-Bus and Enchant zero-length messages.
    if _message and (
      "org.freedesktop.Avahi" in _message
      or "enchant_dict_check: assertion 'len' failed" in _message
    ):
      _ignored = True
    else:
      GLib.log_default_handler(_domain, _level, _message, _user_data)  # Forward all other GLib logs normally.
    return

  _flags = GLib.LogLevelFlags.LEVEL_WARNING | GLib.LogLevelFlags.LEVEL_CRITICAL  # Match warning and critical levels.
  GLib.log_set_handler(None, _flags, _log_handler, None)  # Filter default application log domain.
  GLib.log_set_handler("Gtk", _flags, _log_handler, None)  # Filter Gtk domain warnings.
  return

#
#-- Program entry point.
#

def _main():
  # Parse command-line options and launch the GTK3 application window.
  signal.signal(signal.SIGINT, signal.SIG_DFL)
  _install_glib_log_filters()  # Suppress known GLib log noise from Avahi print discovery and Enchant empty-span checks.
  _target = None
  for _arg in sys.argv[1:]:
    if _arg in ("-h", "--help"):
      _about()
    elif _arg in ("-v", "--version"):
      _version()
    elif _arg.startswith("-"):
      _error("invalid option -- '" + _arg + "'")
    elif _target is None:
      _target = _arg
    else:
      _error("extra operand '" + _arg + "'")
  _win = _document_window(_target)
  _win.show_all()
  _win._textview.grab_focus()
  Gtk.main()

if __name__ == "__main__":
  _main()


