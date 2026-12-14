#!/usr/bin/env python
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
#
#
#  To Do:            -
#

import os, sys, signal
import cairo
import gi

NAME = "py-pad"
VERSION = "0.6.0014"

DEFAULT_WIDTH = 900
DEFAULT_HEIGHT = 750
PAGE_WIDTH = 680
PAGE_HEIGHT = 900
TOP_MARGIN = 50
BOTTOM_MARGIN = 50
LEFT_MARGIN = 50
RIGHT_MARGIN = 50
DEFAULT_FONT = "Sans 11"

gi.require_version("PangoCairo", "1.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, GLib, GdkPixbuf, Pango, PangoCairo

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
  #  Write command-line usage instructions to standard output and exit.
  sys.stdout.write(
    "Usage: " + os.path.basename(sys.argv[0]) + " [OPTION]... [FILE]\n"
    "A very simple document editor using GTK3.\n\n"
    "  -h, --help     display this help and exit\n"
    "  -v, --version  output version information and exit\n"
  )
  raise SystemExit


def _version():
  #  Write program version and GPLv3+ license summary to standard output and exit.
  sys.stdout.write(
    os.path.basename(sys.argv[0]) + " " + VERSION + "\n"
    "License GPLv3+: GNU GPL version 3 or later <https://gnu.org>.\n"
    "This is free software: you are free to change and redistribute it.\n"
  )
  raise SystemExit


def _error(_message):
  #  Write a formatted error message to standard error and exit.
  sys.stderr.write(os.path.basename(sys.argv[0]) + ": " + _message + "\n")
  raise SystemExit


#
#-- Structured document model (independent of GTK rendering).
#

class _text_run(object):
  #  Represent a contiguous span of text sharing identical character styling.

  def __init__(self, _text=u"", _font="Sans", _size=11.0, _bold=False,
               _italic=False, _underline=False, _rgba=None):
    if not isinstance(_text, _unicode):
      _text = _text.decode("utf-8", errors="replace")
    self.text = _text  # Unicode string for this run.
    self.font = _font  # Font family name (e.g. "Sans", "Serif").
    self.size = float(_size)  # Point size as float.
    self.bold = bool(_bold)  # Bold weight flag.
    self.italic = bool(_italic)  # Italic slant flag.
    self.underline = bool(_underline)  # Single underline flag.
    self.rgba = _rgba  # Optional (r, g, b, a) float tuple, or None for default black.

  def same_style(self, _other):
    #  Return True when two runs have identical formatting and can be merged.
    _result = (
      self.font == _other.font
      and abs(self.size - _other.size) < 0.01
      and self.bold == _other.bold
      and self.italic == _other.italic
      and self.underline == _other.underline
      and self.rgba == _other.rgba
    )
    return _result

  def clone(self, _new_text=None):
    #  Create an independent copy of this run, optionally replacing its text.
    _text = self.text if _new_text is None else _new_text
    _result = _text_run(
      _text, self.font, self.size, self.bold, self.italic, self.underline, self.rgba
    )
    return _result


class _paragraph(object):
  #  Represent a single paragraph with alignment, list metadata, and ordered text runs.

  def __init__(self, _align="left", _list_style="none", _list_start=1, _runs=None):
    self.align = _align  # Justification mode: "left", "center", "right", or "justify".
    self.list_style = _list_style  # List type: "none", "bullet", "dec", "lcltr", "ucltr", "lcrm", "ucrm".
    self.list_start = int(_list_start)  # Starting sequence number for ordered list blocks.
    self.runs = list(_runs) if _runs is not None else []  # Ordered list of _text_run instances.

  def plain_text(self):
    #  Return the concatenated plain text of all runs in this paragraph (excluding list markers).
    _result = u"".join(_run.text for _run in self.runs)
    return _result

  def length(self):
    #  Return the total character count of this paragraph's content runs.
    _result = sum(len(_run.text) for _run in self.runs)
    return _result

  def normalize_runs(self):
    #  Merge adjacent runs with identical formatting and discard empty runs.
    _merged = []
    for _run in self.runs:
      if len(_run.text) > 0:
        if _merged and _merged[-1].same_style(_run):
          _merged[-1].text += _run.text
        else:
          _merged.append(_run)
    self.runs = _merged


class _document_model(object):
  #  Store the complete structured document as an ordered list of paragraphs and runs.

  def __init__(self, _default_font="Sans", _default_size=11.0):
    self.default_font = _default_font  # Base font family name for unstyled text.
    self.default_size = float(_default_size)  # Base point size for unstyled text.
    self.paragraphs = [_paragraph()]  # Always maintain at least one paragraph in the document.
    self.modified = False  # Track whether edits have occurred since last load or save.
    self._undo_stack = []  # Stack of (cloned_paragraphs, cursor_pos) snapshots.
    self._redo_stack = []  # Stack of undone (cloned_paragraphs, cursor_pos) snapshots.

  def clear(self):
    #  Reset the document back to a single empty default paragraph.
    self.paragraphs = [_paragraph()]
    self.modified = False
    self._undo_stack = []
    self._redo_stack = []

  def _clone_paragraphs(self):
    #  Return a deep copy of self.paragraphs and all contained _text_run objects.
    _copies = []
    for _para in self.paragraphs:
      _run_copies = [_run.clone() for _run in _para.runs]
      _copies.append(_paragraph(_para.align, _para.list_style, _para.list_start, _run_copies))
    _result = _copies
    return _result

  def push_undo(self, _cursor_pos=(0, 0)):
    #  Save the current document paragraphs and cursor position onto the undo stack.
    self._undo_stack.append((self._clone_paragraphs(), _cursor_pos))
    if len(self._undo_stack) > 100:
      del self._undo_stack[0]
    self._redo_stack = []

  def undo(self, _current_cursor=(0, 0)):
    #  Restore the previous snapshot from _undo_stack and return its cursor position (or None).
    _result = None
    if self._undo_stack:
      self._redo_stack.append((self._clone_paragraphs(), _current_cursor))
      _paras, _pos = self._undo_stack.pop()
      self.paragraphs = _paras
      self.modified = True
      _result = _pos
    return _result

  def redo(self, _current_cursor=(0, 0)):
    #  Re-apply the most recently undone snapshot from _redo_stack and return its cursor (or None).
    _result = None
    if self._redo_stack:
      self._undo_stack.append((self._clone_paragraphs(), _current_cursor))
      _paras, _pos = self._redo_stack.pop()
      self.paragraphs = _paras
      self.modified = True
      _result = _pos
    return _result

  def can_undo(self):
    #  Return True when at least one undo snapshot is available.
    _result = len(self._undo_stack) > 0
    return _result

  def can_redo(self):
    #  Return True when at least one redo snapshot is available.
    _result = len(self._redo_stack) > 0
    return _result

  def get_list_number(self, _para_index):
    #  Compute the 1-based sequence number for _para_index within its contiguous list block.
    _result = 1
    if 0 <= _para_index < len(self.paragraphs):
      _target_style = self.paragraphs[_para_index].list_style
      if _target_style not in ("none", "bullet"):
        #  Walk backward through adjacent paragraphs sharing the same ordered list style.
        _first_idx = _para_index
        while _first_idx > 0 and self.paragraphs[_first_idx - 1].list_style == _target_style:
          _first_idx -= 1
        #  Add the paragraph's offset within the block to the block's starting number.
        _base_start = max(1, self.paragraphs[_first_idx].list_start)
        _result = _base_start + (_para_index - _first_idx)
    return _result

  def format_list_marker(self, _para_index):
    #  Build the rendered marker prefix string (bullet, decimal, alphabetic, or Roman numeral).
    _result = u""
    if 0 <= _para_index < len(self.paragraphs):
      _para = self.paragraphs[_para_index]
      if _para.list_style == "bullet":
        #  Use Unicode bullet character (U+2022) followed by a tab to align with the text column.
        _result = _unichr(0x2022) + u"\t"
      elif _para.list_style != "none":
        _num = self.get_list_number(_para_index)
        if _para.list_style == "dec":
          _result = _unicode(_num) + u".\t"
        elif _para.list_style in ("lcltr", "ucltr"):
          #  Convert positive integer to base-26 spreadsheet-style letters (a..z, aa..zz).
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
          #  Convert positive integer to standard subtractive Roman numerals.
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

  def style_at(self, _para_index, _char_offset):
    #  Return an empty _text_run template matching the active character style at a position.
    _result = _text_run(u"", self.default_font, self.default_size)
    if 0 <= _para_index < len(self.paragraphs):
      _para = self.paragraphs[_para_index]
      if not _para.runs:
        #  Inherit character style from the nearest preceding non-empty paragraph.
        _prev_idx = _para_index - 1
        while _prev_idx >= 0 and not self.paragraphs[_prev_idx].runs:
          _prev_idx -= 1
        if _prev_idx >= 0:
          _result = self.paragraphs[_prev_idx].runs[-1].clone(u"")
      else:
        _cursor = 0
        _chosen = _para.runs[0]
        for _run in _para.runs:
          _end = _cursor + len(_run.text)
          if _char_offset <= _end:
            _chosen = _run
            break
          _cursor = _end
          _chosen = _run
        _result = _chosen.clone(u"")
    return _result

  def insert_text(self, _para_index, _char_offset, _text, _style_run=None):
    #  Insert Unicode text (including newlines) into the model and return the new (para, offset) cursor.
    if not isinstance(_text, _unicode):
      _text = _text.decode("utf-8", errors="replace")
    _cur_para = max(0, min(_para_index, len(self.paragraphs) - 1))
    _para = self.paragraphs[_cur_para]
    _cur_off = max(0, min(_char_offset, _para.length()))
    _lines = _text.split(u"\n")
    for _line_idx, _segment in enumerate(_lines):
      _para = self.paragraphs[_cur_para]
      if len(_segment) > 0:
        #  Split the target run at _cur_off and insert the newly styled text segment.
        _template = _style_run if _style_run is not None else self.style_at(_cur_para, _cur_off)
        _new_run = _template.clone(_segment)
        _updated_runs = []
        _pos = 0
        _inserted = False
        for _run in _para.runs:
          _run_end = _pos + len(_run.text)
          if not _inserted and _cur_off <= _run_end:
            _split_at = _cur_off - _pos
            if _split_at > 0:
              _updated_runs.append(_run.clone(_run.text[:_split_at]))
            _updated_runs.append(_new_run)
            if _split_at < len(_run.text):
              _updated_runs.append(_run.clone(_run.text[_split_at:]))
            _inserted = True
          else:
            _updated_runs.append(_run)
          _pos = _run_end
        if not _inserted:
          _updated_runs.append(_new_run)
        _para.runs = _updated_runs
        _para.normalize_runs()
        _cur_off += len(_segment)
      if _line_idx < len(_lines) - 1:
        #  Split the current paragraph at _cur_off to create a new paragraph below it.
        _left_runs = []
        _right_runs = []
        _pos = 0
        for _run in _para.runs:
          _run_end = _pos + len(_run.text)
          if _run_end <= _cur_off:
            _left_runs.append(_run)
          elif _pos >= _cur_off:
            _right_runs.append(_run)
          else:
            _cut = _cur_off - _pos
            _left_runs.append(_run.clone(_run.text[:_cut]))
            _right_runs.append(_run.clone(_run.text[_cut:]))
          _pos = _run_end
        _para.runs = _left_runs
        _para.normalize_runs()
        #  Exit list mode in place when pressing Enter on an empty list paragraph.
        if _para.list_style != "none" and len(_left_runs) == 0 and len(_right_runs) == 0:
          _para.list_style = "none"
          _para.list_start = 1
          _cur_off = 0
        else:
          _new_para = _paragraph(_para.align, _para.list_style, 1, _right_runs)
          _new_para.normalize_runs()
          self.paragraphs.insert(_cur_para + 1, _new_para)
          _cur_para += 1
          _cur_off = 0

    self.modified = True
    _result = (_cur_para, _cur_off)
    return _result

  def delete_range(self, _start_para, _start_off, _end_para, _end_off):
    #  Remove all text and paragraph breaks between (_start_para, _start_off) and (_end_para, _end_off).
    if (_start_para, _start_off) > (_end_para, _end_off):
      _start_para, _start_off, _end_para, _end_off = _end_para, _end_off, _start_para, _start_off
    _start_para = max(0, min(_start_para, len(self.paragraphs) - 1))
    _end_para = max(0, min(_end_para, len(self.paragraphs) - 1))
    _first = self.paragraphs[_start_para]
    _last = self.paragraphs[_end_para]
    _start_off = max(0, min(_start_off, _first.length()))
    _end_off = max(0, min(_end_off, _last.length()))

    if (_start_para + 1 == _end_para and _start_off == 0 and _end_off == 0
        and _first.length() == 0 and _first.list_style == "none" and _last.list_style != "none"):
      #  Delete the empty line immediately above a list item so the list item moves up intact.
      del self.paragraphs[_start_para]
    else:
      #  Preserve runs strictly before _start_off in _first and strictly after _end_off in _last.
      _head_runs = []
      _pos = 0
      for _run in _first.runs:
        _run_end = _pos + len(_run.text)
        if _run_end <= _start_off:
          _head_runs.append(_run)
        elif _pos < _start_off:
          _head_runs.append(_run.clone(_run.text[:_start_off - _pos]))
        _pos = _run_end
      _tail_runs = []
      _pos = 0
      for _run in _last.runs:
        _run_end = _pos + len(_run.text)
        if _pos >= _end_off:
          _tail_runs.append(_run)
        elif _run_end > _end_off:
          _tail_runs.append(_run.clone(_run.text[_end_off - _pos:]))
        _pos = _run_end
      _first.runs = _head_runs + _tail_runs
      _first.normalize_runs()
      if _end_para > _start_para:
        #  Delete any intermediate and trailing paragraphs spanned by the selection.
        del self.paragraphs[_start_para + 1 : _end_para + 1]

    if len(self.paragraphs) == 0:
      self.paragraphs = [_paragraph()]
    self.modified = True
    _result = (_start_para, _start_off)
    return _result

  def apply_run_style(self, _start_para, _start_off, _end_para, _end_off, **_attrs):
    #  Update character style attributes (font, size, bold, italic, underline, rgba) over a selection.
    if (_start_para, _start_off) > (_end_para, _end_off):
      _start_para, _start_off, _end_para, _end_off = _end_para, _end_off, _start_para, _start_off
    for _p_idx in range(_start_para, _end_para + 1):
      _para = self.paragraphs[_p_idx]
      _sel_from = _start_off if _p_idx == _start_para else 0
      _sel_to = _end_off if _p_idx == _end_para else _para.length()
      if _sel_from >= _sel_to:
        continue
      _new_runs = []
      _pos = 0
      for _run in _para.runs:
        _run_end = _pos + len(_run.text)
        if _run_end <= _sel_from or _pos >= _sel_to:
          _new_runs.append(_run)
        else:
          #  Split partially covered runs so only the selected slice receives the new style.
          if _pos < _sel_from:
            _new_runs.append(_run.clone(_run.text[:_sel_from - _pos]))
          _mid_from = max(_pos, _sel_from) - _pos
          _mid_to = min(_run_end, _sel_to) - _pos
          _styled = _run.clone(_run.text[_mid_from:_mid_to])
          for _key, _val in _attrs.items():
            setattr(_styled, _key, _val)
          _new_runs.append(_styled)
          if _run_end > _sel_to:
            _new_runs.append(_run.clone(_run.text[_sel_to - _pos:]))
        _pos = _run_end
      _para.runs = _new_runs
      _para.normalize_runs()
    self.modified = True


  def apply_paragraph_style(self, _start_para, _end_para, _align=None,
                            _list_style=None, _list_start=None):
    #  Apply alignment or list properties across an inclusive range of paragraphs.
    if _start_para > _end_para:
      _start_para, _end_para = _end_para, _start_para
    for _p_idx in range(_start_para, _end_para + 1):
      if 0 <= _p_idx < len(self.paragraphs):
        _para = self.paragraphs[_p_idx]
        if _align is not None:
          #  Update paragraph justification ("left", "center", "right", or "justify").
          _para.align = _align
        if _list_style is not None:
          #  Set or clear list formatting; reset start counter when disabling lists.
          _para.list_style = _list_style
          if _list_style == "none":
            _para.list_start = 1
        if _list_start is not None and _p_idx == _start_para:
          #  Store the starting sequence number on the first paragraph of the selection.
          _para.list_start = max(1, int(_list_start))
    self.modified = True


#
#-- Main GTK3 Window & View Renderer (preserving original WordPad UI).
#

class _py_pad(Gtk.Window):
  #  Main application window hosting the menus, two toolbars, page view, and model sync.

  def __init__(self, _filename=None):
    super(_py_pad, self).__init__(title=NAME)
    self.set_default_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)
    self.set_position(Gtk.WindowPosition.CENTER)

    self._current_file = _filename  # Path of the active document, or None if untitled.
    self._syncing_view = False  # True while _sync_view_from_model rebuilds Gtk.TextBuffer.
    self._updating_toolbar = False  # True while programmatic UI updates run on toolbar widgets.
    self._tag_cache = {}  # Pool of reusable Gtk.TextTag instances keyed by style tuple.
    self._para_line_map = []  # List of (buffer_line_start, marker_char_len) per paragraph.
    self._pending_style = None  # Active _text_run template when typing at a collapsed caret.
    self._last_search = ""  # Most recent search query string used in Find dialog.

    #  Extract default font family and point size from DEFAULT_FONT for the model.
    _desc = Pango.FontDescription(DEFAULT_FONT)
    _base_font = _desc.get_family() or "Sans"
    _base_size = float(_desc.get_size()) / float(Pango.SCALE)
    if _base_size <= 0.0:
      _base_size = 11.0
    self._model = _document_model(_base_font, _base_size)

    self._apply_css()

    #  Register window accelerator group so Ctrl+Z / Ctrl+Y and Edit shortcuts trigger menu items.
    self._accel_group = Gtk.AccelGroup()
    self.add_accel_group(self._accel_group)

    #  Top-level vertical container holding menubar, two toolbars, and scrolled page.
    _vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
    self.add(_vbox)

    self._menubar = self._create_menubar()
    _vbox.pack_start(self._menubar, False, False, 0)

    self._toolbar = self._create_toolbar()
    _vbox.pack_start(self._toolbar, False, False, 0)

    self._format_toolbar = self._create_format_toolbar()
    _vbox.pack_start(self._format_toolbar, False, False, 0)

    #  Scrolled container with dark grey WordPad-style desk backdrop around the white page.
    self._scrolled = Gtk.ScrolledWindow()
    self._scrolled.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
    self._scrolled.get_style_context().add_class("desk-backdrop")
    _vbox.pack_start(self._scrolled, True, True, 0)
    #  Center the fixed-width white paper sheet inside the grey desk backdrop.
    _page_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
    _page_box.set_halign(Gtk.Align.CENTER)
    _page_box.set_margin_top(20)
    _page_box.set_margin_bottom(20)
    _page_box.set_margin_start(20)
    _page_box.set_margin_end(20)

    #  Create the document Gtk.TextView styled as a physical sheet of paper.
    self._textview = Gtk.TextView()
    self._textview.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
    self._textview.set_size_request(PAGE_WIDTH, PAGE_HEIGHT)
    self._textview.set_left_margin(LEFT_MARGIN)
    self._textview.set_right_margin(RIGHT_MARGIN)
    self._textview.set_top_margin(TOP_MARGIN)
    self._textview.set_bottom_margin(BOTTOM_MARGIN)
    self._textview.get_style_context().add_class("document-page")

    self._buffer = self._textview.get_buffer()
    self._setup_tags()

    #  Connect buffer mutation and caret movement signals to synchronize with _document_model.
    self._buffer.connect("insert-text", self._on_buffer_insert_text)
    self._buffer.connect("delete-range", self._on_buffer_delete_range)
    self._buffer.connect("mark-set", self._on_buffer_mark_set)
    self._textview.connect("key-press-event", self._on_textview_key_press)

    _page_box.pack_start(self._textview, False, False, 0)
    self._scrolled.add(_page_box)

    self.connect("delete-event", self._on_window_delete)

    #  Render the initial empty document and load any file passed on the command line.
    self._sync_view_from_model((0, 0), (0, 0))
    if self._current_file is not None:
      self._load_file(self._current_file)
    self._update_title()
    self._textview.grab_focus()  # Set focus to the text view.

  def _apply_css(self):
    #  Apply WordPad-inspired desk backdrop and crisp white page shadow styling.
    _css = b"""
    .desk-backdrop {
      background-color: #808080;
    }
    .document-page {
      background-color: #ffffff;
      color: #000000;
      border: 1px solid #404040;
      box-shadow: 3px 3px 6px rgba(0, 0, 0, 0.4);
    }
    """
    _provider = Gtk.CssProvider()
    _provider.load_from_data(_css)
    Gtk.StyleContext.add_provider_for_screen(
      Gdk.Screen.get_default(),
      _provider,
      Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
    )

  def _create_menubar(self):
    #  Build the menu bar (File, Edit, Search, View, Format, Help).
    _menubar = Gtk.MenuBar()

    #  File menu: New, Open, Save, Save As, Print, Exit.
    _file_menu = Gtk.Menu()
    _file_item = Gtk.MenuItem.new_with_mnemonic("_File")
    _file_item.set_submenu(_file_menu)
    for _label, _callback in [
      ("_New", self._on_new),
      ("_Open...", self._on_open),
      ("_Save", self._on_save),
      ("Save _As...", self._on_save_as),
      (None, None),
      ("_Print...", self._on_print),
      (None, None),
      ("E_xit", self._on_quit)
    ]:
      if _label is None:
        _file_menu.append(Gtk.SeparatorMenuItem())
      else:
        _menu_item = Gtk.MenuItem.new_with_mnemonic(_label)
        _menu_item.connect("activate", _callback)
        _file_menu.append(_menu_item)
    _menubar.append(_file_item)

    #  Edit menu: Undo, Redo | Cut, Copy, Paste | Select All.
    _edit_menu = Gtk.Menu()
    _edit_item = Gtk.MenuItem.new_with_mnemonic("_Edit")
    _edit_item.set_submenu(_edit_menu)
    for _label, _accel, _callback in [
      ("_Undo", "<Control>z", self._on_undo),
      ("_Redo", "<Control>y", self._on_redo),
      (None, None, None),
      ("Cu_t", "<Control>x", self._on_cut),
      ("_Copy", "<Control>c", self._on_copy),
      ("_Paste", "<Control>v", self._on_paste),
      (None, None, None),
      ("Select _All", "<Control>a", self._on_select_all)
    ]:
      if _label is None:
        _edit_menu.append(Gtk.SeparatorMenuItem())
      else:
        _menu_item = Gtk.MenuItem.new_with_mnemonic(_label)
        if _accel is not None:
          _key, _mods = Gtk.accelerator_parse(_accel)
          _menu_item.add_accelerator("activate", self._accel_group, _key, _mods, Gtk.AccelFlags.VISIBLE)
        _menu_item.connect("activate", _callback)
        if _label == "_Undo":
          self._menu_undo = _menu_item
          _menu_item.set_sensitive(False)
        elif _label == "_Redo":
          self._menu_redo = _menu_item
          _menu_item.set_sensitive(False)
        _edit_menu.append(_menu_item)
    _menubar.append(_edit_item)


    #  Search menu placeholder: Find...
    _search_menu = Gtk.Menu()
    _search_item = Gtk.MenuItem.new_with_mnemonic("_Search")
    _search_item.set_submenu(_search_menu)
    _mi_find = Gtk.MenuItem.new_with_mnemonic("_Find...")
    _mi_find.connect("activate", self._on_find_dialog)
    _search_menu.append(_mi_find)
    _menubar.append(_search_item)

    #  View menu: Toolbar, Format Bar.
    _view_menu = Gtk.Menu()
    _view_item = Gtk.MenuItem.new_with_mnemonic("_View")
    _view_item.set_submenu(_view_menu)
    _chk_tb = Gtk.CheckMenuItem.new_with_mnemonic("_Toolbar")
    _chk_tb.set_active(True)
    _chk_tb.connect("toggled", lambda _w: self._toolbar.set_visible(_w.get_active()))
    _view_menu.append(_chk_tb)
    _chk_fb = Gtk.CheckMenuItem.new_with_mnemonic("_Format Bar")
    _chk_fb.set_active(True)
    _chk_fb.connect("toggled", lambda _w: self._format_toolbar.set_visible(_w.get_active()))
    _view_menu.append(_chk_fb)
    _menubar.append(_view_item)

    #  Format menu: Font, Bullet Style, Numbering, Paragraph.
    _fmt_menu = Gtk.Menu()
    _fmt_item = Gtk.MenuItem.new_with_mnemonic("F_ormat")
    _fmt_item.set_submenu(_fmt_menu)
    for _label, _callback in [
      ("_Font...", self._on_font_dialog),
      ("_Bullet Style", lambda _w: self._toggle_list("bullet")),
      ("_Numbering...", self._on_format_numbering_dialog),
      ("_Paragraph...", self._on_paragraph_dialog)
    ]:
      _menu_item = Gtk.MenuItem.new_with_mnemonic(_label)
      _menu_item.connect("activate", _callback)
      _fmt_menu.append(_menu_item)
    _menubar.append(_fmt_item)

    #  Help menu: About.
    _help_menu = Gtk.Menu()
    _help_item = Gtk.MenuItem.new_with_mnemonic("_Help")
    _help_item.set_submenu(_help_menu)
    _mi_about = Gtk.MenuItem.new_with_mnemonic("_About " + NAME)
    _mi_about.connect("activate", self._on_about_dialog)
    _help_menu.append(_mi_about)
    _menubar.append(_help_item)

    _result = _menubar
    return _result

  def _create_toolbar(self):
    #  Build the standard toolbar (New, Open, Save, Print | Cut, Copy, Paste | Find).
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)
    _toolbar.set_icon_size(Gtk.IconSize.LARGE_TOOLBAR)

    for _icon, _tip, _callback in [
      ("document-new", "New", self._on_new),
      ("document-open", "Open", self._on_open),
      ("document-save", "Save", self._on_save),
      ("document-print", "Print", self._on_print),
      (None, None, None),
      ("edit-cut", "Cut", self._on_cut),
      ("edit-copy", "Copy", self._on_copy),
      ("edit-paste", "Paste", self._on_paste),
      (None, None, None),
      ("edit-find", "Find", self._on_find_dialog)
    ]:
      if _icon is None:

        _spacer_font = Gtk.SeparatorToolItem()
        _spacer_font.set_draw(False)
        _spacer_font.set_size_request(5, -1)  # Force 5px gap.
        _toolbar.insert(_spacer_font, -1)

        _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

        _spacer_font = Gtk.SeparatorToolItem()
        _spacer_font.set_draw(False)
        _spacer_font.set_size_request(5, -1)  # Force 5px gap.
        _toolbar.insert(_spacer_font, -1)
      else:
        _btn = Gtk.ToolButton()
        _btn.set_icon_name(_icon)
        _btn.set_tooltip_text(_tip)
        _btn.connect("clicked", _callback)
        _toolbar.insert(_btn, -1)

    _result = _toolbar
    return _result

  def _create_format_toolbar(self):
    #  Build the formatting toolbar (Font, Size, List icon combo | B, I, U, Color | Left, Center, Right).
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)
    _toolbar.set_icon_size(Gtk.IconSize.LARGE_TOOLBAR)

    #  Font family combo box populated from Pango system font families.
    self._font_combo = Gtk.ComboBoxText()
    self._font_combo.set_size_request(192, -1)  # Lock width so hover CSS cannot shrink it.
    _pango_ctx = self.get_pango_context()
    _families = sorted([_f.get_name() for _f in _pango_ctx.list_families()])
    if not _families:
      _families = ["Sans", "Serif", "Monospace"]
    for _idx, _name in enumerate(_families):
      self._font_combo.append_text(_name)
      if _name == self._model.default_font:
        self._font_combo.set_active(_idx)
    if self._font_combo.get_active() < 0:
      self._font_combo.set_active(0)
    self._font_combo.connect("changed", self._on_font_combo_changed)
    _ti_font = Gtk.ToolItem()
    _ti_font.add(self._font_combo)
    _toolbar.insert(_ti_font, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(10, -1)  # Force 10px gap between font family and size dropdowns.
    _toolbar.insert(_spacer_font, -1)

    #  Font point-size combo box.
    self._size_combo = Gtk.ComboBoxText()
    self._size_combo.set_size_request(56, -1)  # Lock width so hover CSS cannot shrink it.
    _sizes = ["8", "9", "10", "11", "12", "14", "16", "18", "20", "22", "24", "26", "28", "36", "48", "72"]
    for _idx, _sz in enumerate(_sizes):
      self._size_combo.append_text(_sz)
      if float(_sz) == self._model.default_size:
        self._size_combo.set_active(_idx)
    if self._size_combo.get_active() < 0:
      self._size_combo.set_active(3)
    self._size_combo.connect("changed", self._on_size_combo_changed)
    _ti_size = Gtk.ToolItem()
    _ti_size.add(self._size_combo)
    _toolbar.insert(_ti_size, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(10, -1)  # Force 10px gap between font family and size dropdowns.
    _toolbar.insert(_spacer_font, -1)

    #  Compact icon-only list style combo box placed directly after font size.
    _list_store = Gtk.ListStore(str, GdkPixbuf.Pixbuf)
    for _code in ["none", "bullet", "dec", "lcltr", "ucltr", "lcrm", "ucrm"]:
      _list_store.append([_code, self._make_list_icon(_code)])
    self._list_combo = Gtk.ComboBox.new_with_model(_list_store)
    self._list_combo.set_size_request(56, -1)  # Lock width so hover CSS cannot shrink it.
    _r_pix = Gtk.CellRendererPixbuf()
    self._list_combo.pack_start(_r_pix, False)
    self._list_combo.add_attribute(_r_pix, "pixbuf", 1)
    self._list_combo.set_active(0)
    self._list_combo.set_tooltip_text("List Style")
    self._list_combo.connect("changed", self._on_list_combo_changed)
    _ti_list = Gtk.ToolItem()
    _ti_list.add(self._list_combo)
    _toolbar.insert(_ti_list, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    #  Bold, Italic, Underline, and Color buttons.
    self._btn_bold = Gtk.ToggleToolButton()
    self._btn_bold.set_icon_name("format-text-bold")
    self._btn_bold.set_tooltip_text("Bold")
    self._btn_bold.connect("toggled", lambda _w: self._toggle_char_attr("bold", _w.get_active()))
    _toolbar.insert(self._btn_bold, -1)

    self._btn_italic = Gtk.ToggleToolButton()
    self._btn_italic.set_icon_name("format-text-italic")
    self._btn_italic.set_tooltip_text("Italic")
    self._btn_italic.connect("toggled", lambda _w: self._toggle_char_attr("italic", _w.get_active()))
    _toolbar.insert(self._btn_italic, -1)

    self._btn_underline = Gtk.ToggleToolButton()
    self._btn_underline.set_icon_name("format-text-underline")
    self._btn_underline.set_tooltip_text("Underline")
    self._btn_underline.connect("toggled", lambda _w: self._toggle_char_attr("underline", _w.get_active()))
    _toolbar.insert(self._btn_underline, -1)

    self._current_rgba = Gdk.RGBA()
    self._current_rgba.red, self._current_rgba.green, self._current_rgba.blue, self._current_rgba.alpha = (0.0, 0.0, 0.0, 1.0)
    self._btn_color = Gtk.ToolButton()
    self._btn_color.set_icon_name("gtk-select-color")
    self._btn_color.set_tooltip_text("Color")
    self._btn_color.connect("clicked", self._on_color_button_clicked)
    _toolbar.insert(self._btn_color, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Visible vertical bar.

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)
    _spacer_font.set_size_request(5, -1)  # Force 5px gap.
    _toolbar.insert(_spacer_font, -1)

    #  Paragraph alignment radio buttons (Left, Center, Right).
    self._align_buttons = {}
    _group = None
    for _align, _icon, _tip in [
      ("left", "format-justify-left", "Align Left"),
      ("center", "format-justify-center", "Center"),
      ("right", "format-justify-right", "Align Right")
    ]:
      _rb = Gtk.RadioToolButton(group=_group)
      if _group is None:
        _group = _rb
      _rb.set_icon_name(_icon)
      _rb.set_tooltip_text(_tip)
      _rb.connect("toggled", lambda _w, _a=_align: self._on_align_toggled(_w, _a))
      self._align_buttons[_align] = _rb
      _toolbar.insert(_rb, -1)

    _result = _toolbar
    return _result

  def _make_color_icon(self, _rgba):
    #  Draw a classic WordPad 'A' glyph with a horizontal color swatch bar underneath.
    _surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 16, 16)
    _cr = cairo.Context(_surface)
    _cr.set_source_rgb(0.1, 0.1, 0.1)
    _cr.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    _cr.set_font_size(11.5)
    _cr.move_to(3.5, 11.0)
    _cr.show_text("A")
    #  Draw the active foreground color bar along the bottom of the icon.
    _cr.set_source_rgba(_rgba.red, _rgba.green, _rgba.blue, _rgba.alpha)
    _cr.rectangle(1.0, 12.5, 14.0, 3.0)
    _cr.fill()
    _pixbuf = Gdk.pixbuf_get_from_surface(_surface, 0, 0, 16, 16)
    _img = Gtk.Image.new_from_pixbuf(_pixbuf)
    _img.show()
    _result = _img
    return _result

  def _on_color_button_clicked(self, _widget):
    #  Open a ColorChooserDialog and apply the selected color to text or pending style.
    _dlg = Gtk.ColorChooserDialog(title="Color", parent=self)
    _dlg.set_rgba(self._current_rgba)
    if _dlg.run() == Gtk.ResponseType.OK:
      _c = _dlg.get_rgba()
      self._current_rgba = _c
      _rgba = (round(_c.red, 4), round(_c.green, 4), round(_c.blue, 4), round(_c.alpha, 4))
      _start_pos, _end_pos = self._get_model_selection()
      if _start_pos != _end_pos:
        self._model.push_undo(_start_pos)
        self._model.apply_run_style(*(_start_pos + _end_pos), rgba=_rgba)
        self._sync_view_from_model(_start_pos, _end_pos)
      else:
        _style = self._active_style()
        _style.rgba = _rgba
        self._pending_style = _style
    _dlg.destroy()

  def _on_bullet_toggled(self, _widget):
    #  Toggle bullet list mode when the dedicated Bullets toolbar button is clicked.
    if self._updating_toolbar:
      return
    _next = "bullet" if _widget.get_active() else "none"
    _start_pos, _end_pos = self._get_model_selection()
    self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_next, _list_start=1)
    self._sync_view_from_model(_start_pos, _end_pos)

  def _make_list_icon(self, _style):
    #  Draw a 24x24 Cairo pixbuf thumbnail representing the given list style for the combo box.
    _size = Gtk.IconSize.LARGE_TOOLBAR << 3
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
    #  Register reusable paragraph alignment, list indentation, and inline styling tags.
    self._buffer.create_tag("align_left", justification=Gtk.Justification.LEFT)
    self._buffer.create_tag("align_center", justification=Gtk.Justification.CENTER)
    self._buffer.create_tag("align_right", justification=Gtk.Justification.RIGHT)
    self._buffer.create_tag("align_justify", justification=Gtk.Justification.FILL)
    _tabs = Pango.TabArray.new(1, True)
    _tabs.set_tab(0, Pango.TabAlign.LEFT, 36)
    self._buffer.create_tag("list_indent", left_margin=LEFT_MARGIN, indent=-36, tabs=_tabs)
    self._buffer.create_tag("list_marker", editable=False)
    self._buffer.create_tag("bold", weight=Pango.Weight.BOLD)
    self._buffer.create_tag("italic", style=Pango.Style.ITALIC)
    self._buffer.create_tag("underline", underline=Pango.Underline.SINGLE)


  def _get_run_tags(self, _run):
    #  Return a list of pooled Gtk.TextTag objects matching a _text_run's formatting.
    _tags = []
    _tag_table = self._buffer.get_tag_table()
    if _run.bold:
      _tags.append(_tag_table.lookup("bold"))
    if _run.italic:
      _tags.append(_tag_table.lookup("italic"))
    if _run.underline:
      _tags.append(_tag_table.lookup("underline"))

    #  Look up or create a cached tag for this (font_family, point_size) pair.
    _font_key = ("font", _run.font, round(_run.size, 2))
    _font_tag = self._tag_cache.get(_font_key)
    if _font_tag is None:
      _font_tag = self._buffer.create_tag(None, family=_run.font, size_points=_run.size)
      self._tag_cache[_font_key] = _font_tag
    _tags.append(_font_tag)

    #  Look up or create a cached tag for foreground RGBA color when explicitly set.
    if _run.rgba is not None:
      _color_key = ("rgba", _run.rgba)
      _color_tag = self._tag_cache.get(_color_key)
      if _color_tag is None:
        _gdk_rgba = Gdk.RGBA()
        _gdk_rgba.red = _run.rgba[0]
        _gdk_rgba.green = _run.rgba[1]
        _gdk_rgba.blue = _run.rgba[2]
        _gdk_rgba.alpha = _run.rgba[3]
        _color_tag = self._buffer.create_tag(None, foreground_rgba=_gdk_rgba)
        self._tag_cache[_color_key] = _color_tag
      _tags.append(_color_tag)

    _result = _tags
    return _result

  def _iter_to_model_pos(self, _iter):
    #  Convert a Gtk.TextIter (including list marker regions) into (_para_index, _char_offset).
    _line = _iter.get_line()
    _line_off = _iter.get_line_offset()
    if len(self._para_line_map) == 0:
      _result = (0, 0)
    else:
      _para_idx = max(0, min(_line, len(self._para_line_map) - 1))
      _marker_len = self._para_line_map[_para_idx][1]
      _para_len = self._model.paragraphs[_para_idx].length()
      #  Clamp offsets inside the non-editable list marker prefix to content offset 0.
      _content_off = max(0, min(_line_off - _marker_len, _para_len))
      _result = (_para_idx, _content_off)
    return _result

  def _model_pos_to_iter(self, _para_idx, _char_offset):
    #  Convert a model (_para_index, _char_offset) into a valid Gtk.TextIter in the buffer.
    _safe_para = max(0, min(_para_idx, len(self._model.paragraphs) - 1))
    _marker_len = self._para_line_map[_safe_para][1] if _safe_para < len(self._para_line_map) else 0
    _safe_off = max(0, min(_char_offset, self._model.paragraphs[_safe_para].length()))
    _res = self._buffer.get_iter_at_line_offset(_safe_para, _marker_len + _safe_off)
    if isinstance(_res, tuple):
      _ok, _iter = _res
      if not _ok:
        _iter = self._buffer.get_end_iter()
    else:
      _iter = _res
    _result = _iter
    return _result

  def _get_model_selection(self):
    #  Return ((start_para, start_off), (end_para, end_off)) ordered from start to end.
    _bounds = self._buffer.get_selection_bounds()
    if len(_bounds) == 2:
      _start_it, _end_it = _bounds
      _start_pos = self._iter_to_model_pos(_start_it)
      _end_pos = self._iter_to_model_pos(_end_it)
      if _start_pos > _end_pos:
        _start_pos, _end_pos = _end_pos, _start_pos
      _result = (_start_pos, _end_pos)
    else:
      _ins_it = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _pos = self._iter_to_model_pos(_ins_it)
      _result = (_pos, _pos)
    return _result


  def _sync_view_from_model(self, _cursor_pos=None, _sel_bound_pos=None):
    #  Rebuild the Gtk.TextBuffer display from self._model while preserving scroll and cursor.
    _vertical_adjust = self._scrolled.get_vadjustment()
    _vertical_position = _vertical_adjust.get_value() if _vertical_adjust is not None else 0.0
    self._syncing_view = True
    try:
      self._buffer.set_text("")
      self._para_line_map = []
      _tag_table = self._buffer.get_tag_table()
      for _p_idx, _para in enumerate(self._model.paragraphs):
        _line_start_off = self._buffer.get_char_count()
        _marker = self._model.format_list_marker(_p_idx)
        _marker_len = len(_marker)
        self._para_line_map.append((_line_start_off, _marker_len))

        #  Insert protected non-editable list marker prefix when paragraph belongs to a list.
        if _marker_len > 0:
          _ins_it = self._buffer.get_end_iter()
          _marker_tags = [_tag_table.lookup("list_marker")]
          if _para.runs:
            _marker_run = _para.runs[0]
          elif _cursor_pos is not None and _cursor_pos[0] == _p_idx and self._pending_style is not None:
            _marker_run = self._pending_style
          else:
            _marker_run = self._model.style_at(_p_idx, 0)
          _marker_tags.extend(self._get_run_tags(_marker_run))
          self._buffer.insert_with_tags(_ins_it, _marker, *_marker_tags)

        #  Insert each formatted _text_run sequentially into the paragraph line.
        for _run in _para.runs:
          if len(_run.text) > 0:
            _ins_it = self._buffer.get_end_iter()
            _run_tags = self._get_run_tags(_run)
            self._buffer.insert_with_tags(_ins_it, _run.text, *_run_tags)

        if _p_idx < len(self._model.paragraphs) - 1:
          _ins_it = self._buffer.get_end_iter()
          self._buffer.insert(_ins_it, "\n")

        #  Apply paragraph-level alignment and hanging list indentation across the line.
        _line_res = self._buffer.get_iter_at_line(_p_idx)
        _p_start_it = _line_res[1] if isinstance(_line_res, tuple) else _line_res
        _p_end_it = _p_start_it.copy()
        if not _p_end_it.ends_line():
          _p_end_it.forward_to_line_end()
        _align_tag = _tag_table.lookup("align_" + _para.align)
        if _align_tag is not None:
          self._buffer.apply_tag(_align_tag, _p_start_it, _p_end_it)
        if _para.list_style != "none":
          self._buffer.apply_tag(_tag_table.lookup("list_indent"), _p_start_it, _p_end_it)

      #  Restore the selection or caret position in the newly rendered buffer.
      if _cursor_pos is not None:
        _ins_it = self._model_pos_to_iter(*_cursor_pos)
        if _sel_bound_pos is not None and _sel_bound_pos != _cursor_pos:
          _bound_it = self._model_pos_to_iter(*_sel_bound_pos)
          self._buffer.select_range(_ins_it, _bound_it)
        else:
          self._buffer.place_cursor(_ins_it)
    finally:
      self._syncing_view = False

    if _vertical_adjust is not None:
      def _restore_scroll():
        _vertical_adjust.set_value(_vertical_position)
        return False
      GLib.idle_add(_restore_scroll, priority=GLib.PRIORITY_LOW)
    self._update_title()
    self._sync_toolbar_to_cursor()

  def _schedule_view_sync(self, _cursor_pos, _sel_bound_pos=None):
    #  Defer buffer rebuild until after GTK finishes unwinding active TextBuffer signals.
    def _do_sync():
      self._sync_view_from_model(_cursor_pos, _sel_bound_pos if _sel_bound_pos is not None else _cursor_pos)
      _done = False
      return _done
    GLib.idle_add(_do_sync, priority=GLib.PRIORITY_HIGH_IDLE)

  def _on_buffer_insert_text(self, _buffer, _location, _text, _len):
    #  Intercept user text insertion, update _document_model, and schedule view re-render.
    if not self._syncing_view:
      _buffer.stop_emission_by_name("insert-text")
      if not isinstance(_text, _unicode):
        _text = _text.decode("utf-8", errors="replace")
      if self._buffer.get_has_selection():
        _start_pos, _end_pos = self._get_model_selection()
        self._model.push_undo(_start_pos)
        _ins_para, _ins_off = self._model.delete_range(*(_start_pos + _end_pos))
      else:
        _ins_para, _ins_off = self._iter_to_model_pos(_location)
        self._model.push_undo((_ins_para, _ins_off))
      _style = self._pending_style if self._pending_style is not None else self._model.style_at(_ins_para, _ins_off)
      _new_pos = self._model.insert_text(_ins_para, _ins_off, _text, _style)
      #  Preserve the active character style across a trailing newline into an empty paragraph.
      if _text.endswith(u"\n") and self._model.paragraphs[_new_pos[0]].length() == 0:
        self._pending_style = _style.clone(u"")
      else:
        self._pending_style = None
      self._schedule_view_sync(_new_pos, _new_pos)

  def _on_buffer_delete_range(self, _buffer, _start, _end):
    #  Intercept backspace, delete, or cut operations and update _document_model cleanly.
    if not self._syncing_view:
      _buffer.stop_emission_by_name("delete-range")
      _start_pos = self._iter_to_model_pos(_start)
      _end_pos = self._iter_to_model_pos(_end)
      if _start_pos > _end_pos:
        _start_pos, _end_pos = _end_pos, _start_pos
      self._model.push_undo(_end_pos)

      _start_line_off = _start.get_line_offset()
      _p_idx = _start_pos[0]
      _marker_len = self._para_line_map[_p_idx][1] if _p_idx < len(self._para_line_map) else 0

      if _start_pos == _end_pos and _start_line_off <= _marker_len:
        if self._model.paragraphs[_p_idx].list_style != "none":
          self._model.apply_paragraph_style(_p_idx, _p_idx, _list_style="none")
          _new_pos = (_p_idx, 0)
        elif _p_idx > 0:
          _prev_len = self._model.paragraphs[_p_idx - 1].length()
          _new_pos = self._model.delete_range(_p_idx - 1, _prev_len, _p_idx, 0)
        else:
          _new_pos = (0, 0)
      else:
        _new_pos = self._model.delete_range(_start_pos[0], _start_pos[1], _end_pos[0], _end_pos[1])

      self._pending_style = None
      self._schedule_view_sync(_new_pos, _new_pos)

  def _active_style(self):
    #  Return the pending typing style or the character style under the active caret.
    if self._pending_style is not None:
      _result = self._pending_style.clone(u"")
    else:
      _start_pos, _ = self._get_model_selection()
      _result = self._model.style_at(*_start_pos)
    return _result

  def _toggle_char_attr(self, _attr, _value):
    #  Apply bold/italic/underline to the active selection or store it for upcoming typing.
    if self._updating_toolbar:
      return
    _start_pos, _end_pos = self._get_model_selection()
    if _start_pos != _end_pos:
      self._model.push_undo(_start_pos)
      self._model.apply_run_style(*(_start_pos + _end_pos), **{_attr: _value})
      self._sync_view_from_model(_start_pos, _end_pos)
    else:
      _style = self._active_style()
      setattr(_style, _attr, _value)
      self._pending_style = _style

  def _on_font_combo_changed(self, _widget):
    #  Apply the selected font family to the selection or upcoming typing style.
    if self._updating_toolbar:
      return
    _family = _widget.get_active_text()
    if _family:
      _start_pos, _end_pos = self._get_model_selection()
      if _start_pos != _end_pos:
        self._model.push_undo(_start_pos)
        self._model.apply_run_style(*(_start_pos + _end_pos), font=_family)
        self._sync_view_from_model(_start_pos, _end_pos)
      else:
        _style = self._active_style()
        _style.font = _family
        self._pending_style = _style

  def _on_size_combo_changed(self, _widget):
    #  Apply the selected point size to the selection or upcoming typing style.
    if self._updating_toolbar:
      return
    _size_txt = _widget.get_active_text()
    if _size_txt:
      _size = float(_size_txt)
      _start_pos, _end_pos = self._get_model_selection()
      if _start_pos != _end_pos:
        self._model.push_undo(_start_pos)
        self._model.apply_run_style(*(_start_pos + _end_pos), size=_size)
        self._sync_view_from_model(_start_pos, _end_pos)
      else:
        _style = self._active_style()
        _style.size = _size
        self._pending_style = _style

  def _on_color_set(self, _widget):
    #  Apply the chosen foreground RGBA color to the selection or upcoming typing style.
    if self._updating_toolbar:
      return
    _c = _widget.get_rgba()
    _rgba = (round(_c.red, 4), round(_c.green, 4), round(_c.blue, 4), round(_c.alpha, 4))
    _start_pos, _end_pos = self._get_model_selection()
    if _start_pos != _end_pos:
      self._model.apply_run_style(*(_start_pos + _end_pos), rgba=_rgba)
      self._sync_view_from_model(_start_pos, _end_pos)
    else:
      _style = self._active_style()
      _style.rgba = _rgba
      self._pending_style = _style

  def _on_align_toggled(self, _widget, _align):
    #  Apply justification ("left", "center", "right", "justify") to selected paragraphs.
    if self._updating_toolbar or not _widget.get_active():
      return
    _start_pos, _end_pos = self._get_model_selection()
    self._model.push_undo(_start_pos)
    self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _align=_align)
    self._sync_view_from_model(_start_pos, _end_pos)

  def _toggle_list(self, _list_style):
    #  Toggle a list style on or off across the currently selected paragraphs.
    _start_pos, _end_pos = self._get_model_selection()
    self._model.push_undo(_start_pos)
    _cur = self._model.paragraphs[_start_pos[0]].list_style
    _next = "none" if _cur == _list_style else _list_style
    self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_next, _list_start=1)
    self._sync_view_from_model(_start_pos, _end_pos)

  def _on_list_combo_changed(self, _widget):
    #  Apply the list style selected in the formatting toolbar's Cairo icon combo box.
    if self._updating_toolbar:
      return
    _tree_iter = _widget.get_active_iter()
    if _tree_iter is not None:
      _model = _widget.get_model()
      _code = _model.get_value(_tree_iter, 0)
      _start_pos, _end_pos = self._get_model_selection()
      self._model.push_undo(_start_pos)
      self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_code, _list_start=1)
      self._sync_view_from_model(_start_pos, _end_pos)

  def _on_textview_key_press(self, _widget, _event):
    #  Handle Backspace, Delete, and Left arrow across protected list markers.
    _handled = False
    _keyval = _event.keyval
    _shift_held = bool(_event.state & Gdk.ModifierType.SHIFT_MASK)
    _bounds = self._buffer.get_selection_bounds()
    if _keyval in (Gdk.KEY_BackSpace, Gdk.KEY_Delete, Gdk.KEY_Left) and len(_bounds) != 2:
      _ins_it = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _p_idx = _ins_it.get_line()
      if 0 <= _p_idx < len(self._model.paragraphs):
        _para = self._model.paragraphs[_p_idx]
        _marker_len = self._para_line_map[_p_idx][1] if _p_idx < len(self._para_line_map) else 0
        _line_off = _ins_it.get_line_offset()
        _off = max(0, _line_off - _marker_len)
        if _keyval == Gdk.KEY_Left and not _shift_held and _marker_len > 0 and _line_off <= _marker_len:
          if _p_idx > 0:
            #  Wrap Left arrow from start of list item text to end of previous paragraph.
            _prev_len = self._model.paragraphs[_p_idx - 1].length()
            _target_it = self._model_pos_to_iter(_p_idx - 1, _prev_len)
            self._buffer.place_cursor(_target_it)
          _handled = True
        elif _keyval == Gdk.KEY_BackSpace and _para.list_style != "none" and _line_off <= _marker_len:
          self._model.push_undo((_p_idx, 0))
          if _p_idx == 0:
            #  At the very top of the document, Backspace removes the list marker.
            self._model.apply_paragraph_style(0, 0, _list_style="none")
            self._sync_view_from_model((0, 0), (0, 0))
          else:
            _prev_para = self._model.paragraphs[_p_idx - 1]
            if _prev_para.length() == 0 and _prev_para.list_style == "none":
              #  If the line above is blank, delete the blank line and shift this list item up.
              del self._model.paragraphs[_p_idx - 1]
              self._model.modified = True
              self._sync_view_from_model((_p_idx - 1, 0), (_p_idx - 1, 0))
            else:
              #  Otherwise remove the marker and newline, appending text to the previous paragraph.
              _new_pos = self._model.delete_range(_p_idx - 1, _prev_para.length(), _p_idx, 0)
              self._sync_view_from_model(_new_pos, _new_pos)
          _handled = True
        elif _keyval == Gdk.KEY_Delete and _off == _para.length() and _p_idx + 1 < len(self._model.paragraphs):
          _next_para = self._model.paragraphs[_p_idx + 1]
          if _next_para.list_style != "none":
            self._model.push_undo((_p_idx, _off))
            if _para.length() == 0 and _para.list_style == "none":
              del self._model.paragraphs[_p_idx]
              self._model.modified = True
              self._sync_view_from_model((_p_idx, 0), (_p_idx, 0))
            else:
              _new_pos = self._model.delete_range(_p_idx, _off, _p_idx + 1, 0)
              self._sync_view_from_model(_new_pos, _new_pos)
            _handled = True
    _result = _handled
    return _result

  def _ensure_cursor_visible(self):
    #  Adjust self._scrolled's vertical adjustment so the active caret stays visible inside the viewport.
    _vertical_adjust = self._scrolled.get_vadjustment()
    if _vertical_adjust is not None:
      _ins_it = self._buffer.get_iter_at_mark(self._buffer.get_insert())
      _rect = self._textview.get_iter_location(_ins_it)
      #  Convert buffer y-coordinate to scrolled viewport coordinate (20px _page_box + TOP_MARGIN).
      _offset_y = 20 + TOP_MARGIN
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

  def _on_buffer_mark_set(self, _buffer, _location, _mark):
    #  Keep cursor out of protected list markers, scroll caret onscreen, and sync toolbar.
    if not self._syncing_view and _mark.get_name() == "insert":
      if len(self._buffer.get_selection_bounds()) != 2:
        _p_idx = _location.get_line()
        if 0 <= _p_idx < len(self._para_line_map):
          _marker_len = self._para_line_map[_p_idx][1]
          if _marker_len > 0 and _location.get_line_offset() < _marker_len:
            _res = self._buffer.get_iter_at_line_offset(_p_idx, _marker_len)
            _fixed_it = _res[1] if isinstance(_res, tuple) else _res
            self._syncing_view = True
            try:
              self._buffer.place_cursor(_fixed_it)
            finally:
              self._syncing_view = False
      GLib.idle_add(self._ensure_cursor_visible)
      self._pending_style = None
      self._sync_toolbar_to_cursor()

  def _sync_toolbar_to_cursor(self):
    #  Synchronize all formatting toolbar widgets to reflect the active run and paragraph style.
    self._updating_toolbar = True
    try:
      _start_pos, _ = self._get_model_selection()
      _style = self._active_style()
      _para = self._model.paragraphs[_start_pos[0]]

      #  Update Bold, Italic, and Underline toggle states.
      self._btn_bold.set_active(_style.bold)
      self._btn_italic.set_active(_style.italic)
      self._btn_underline.set_active(_style.underline)

      #  Select matching font family in _font_combo if present.
      _f_model = self._font_combo.get_model()
      for _idx, _row in enumerate(_f_model):
        if _row[0] == _style.font:
          self._font_combo.set_active(_idx)
          break

      #  Select matching font size in _size_combo if present.
      _s_model = self._size_combo.get_model()
      _target_sz = str(int(_style.size)) if _style.size.is_integer() else str(_style.size)
      for _idx, _row in enumerate(_s_model):
        if _row[0] == _target_sz:
          self._size_combo.set_active(_idx)
          break

      #  Track active foreground color for the Color dialog.
      _rgba = Gdk.RGBA()
      if _style.rgba is not None:
        _rgba.red, _rgba.green, _rgba.blue, _rgba.alpha = _style.rgba
      else:
        _rgba.red, _rgba.green, _rgba.blue, _rgba.alpha = (0.0, 0.0, 0.0, 1.0)
      self._current_rgba = _rgba

      #  Activate the radio button matching the current paragraph's alignment.
      _align_btn = self._align_buttons.get(_para.align)
      if _align_btn is not None:
        _align_btn.set_active(True)

      #  Select the current paragraph's list style in _list_combo.
      _l_model = self._list_combo.get_model()
      for _idx, _row in enumerate(_l_model):
        if _row[0] == _para.list_style:
          self._list_combo.set_active(_idx)
          break
    finally:
      self._updating_toolbar = False
    if hasattr(self, "_menu_undo"):
      self._menu_undo.set_sensitive(self._model.can_undo())
    if hasattr(self, "_menu_redo"):
      self._menu_redo.set_sensitive(self._model.can_redo())


  def _on_undo(self, _widget=None):
    #  Revert the document to the previous undo snapshot and re-render the view.
    _cur_pos, _ = self._get_model_selection()
    _restored_pos = self._model.undo(_cur_pos)
    if _restored_pos is not None:
      self._pending_style = None
      self._sync_view_from_model(_restored_pos, _restored_pos)

  def _on_redo(self, _widget=None):
    #  Re-apply the next snapshot from the redo stack and re-render the view.
    _cur_pos, _ = self._get_model_selection()
    _restored_pos = self._model.redo(_cur_pos)
    if _restored_pos is not None:
      self._pending_style = None
      self._sync_view_from_model(_restored_pos, _restored_pos)

  def _on_cut(self, _widget):
    #  Copy selected model text to the GTK clipboard and delete the selection from the model.
    self._on_copy(_widget)
    _start_pos, _end_pos = self._get_model_selection()
    if _start_pos != _end_pos:
      self._model.push_undo(_start_pos)
      _new_pos = self._model.delete_range(*(_start_pos + _end_pos))
      self._sync_view_from_model(_new_pos, _new_pos)

  def _on_copy(self, _widget):
    #  Copy the selected plain text (excluding list markers) to the system clipboard.
    _start_pos, _end_pos = self._get_model_selection()
    if _start_pos != _end_pos:
      _chunks = []
      for _p_idx in range(_start_pos[0], _end_pos[0] + 1):
        _txt = self._model.paragraphs[_p_idx].plain_text()
        _from = _start_pos[1] if _p_idx == _start_pos[0] else 0
        _to = _end_pos[1] if _p_idx == _end_pos[0] else len(_txt)
        _chunks.append(_txt[_from:_to])
      _clip = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
      _clip.set_text(u"\n".join(_chunks), -1)

  def _on_paste(self, _widget):
    #  Paste plain text from the system clipboard into the document model at the cursor.
    _clip = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
    _text = _clip.wait_for_text()
    if _text:
      _start_pos, _end_pos = self._get_model_selection()
      self._model.push_undo(_start_pos)
      if _start_pos != _end_pos:
        _ins_para, _ins_off = self._model.delete_range(*(_start_pos + _end_pos))
      else:
        _ins_para, _ins_off = _start_pos
      _new_pos = self._model.insert_text(_ins_para, _ins_off, _text, self._pending_style)
      self._pending_style = None
      self._sync_view_from_model(_new_pos, _new_pos)

  def _on_select_all(self, _widget):
    #  Select from the start of paragraph 0 to the end of the last paragraph.
    _last_idx = len(self._model.paragraphs) - 1
    _last_len = self._model.paragraphs[_last_idx].length()
    self._sync_view_from_model((0, 0), (_last_idx, _last_len))

  def _on_find_dialog(self, _widget):
    #  Prompt for a search string and highlight the next occurrence in the model.
    _dlg = Gtk.Dialog(title="Find", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_FIND, Gtk.ResponseType.OK)
    _box = _dlg.get_content_area()
    _entry = Gtk.Entry()
    _entry.set_text(self._last_search)
    _entry.set_activates_default(True)
    _dlg.set_default_response(Gtk.ResponseType.OK)
    _box.pack_start(Gtk.Label(label="Find what:"), False, False, 4)
    _box.pack_start(_entry, False, False, 4)
    _dlg.show_all()
    if _dlg.run() == Gtk.ResponseType.OK:
      _query = _entry.get_text()
      if not isinstance(_query, _unicode):
        _query = _query.decode("utf-8", errors="replace")
      self._last_search = _query
      if _query:
        _, _cur_end = self._get_model_selection()
        _total = len(self._model.paragraphs)
        for _step in range(_total + 1):
          _p_idx = (_cur_end[0] + _step) % _total
          _txt = self._model.paragraphs[_p_idx].plain_text()
          _from = _cur_end[1] if _step == 0 else 0
          _hit = _txt.find(_query, _from)
          if _hit >= 0:
            self._sync_view_from_model((_p_idx, _hit), (_p_idx, _hit + len(_query)))
            break
    _dlg.destroy()

  def _on_insert_datetime(self, _widget):
    #  Show a list of formatted date/time strings and insert the user's selection.
    import datetime
    _now = datetime.datetime.now()
    _samples = [
      _now.strftime("%d/%m/%Y"),
      _now.strftime("%d %B %Y"),
      _now.strftime("%A, %d %B %Y"),
      _now.strftime("%H:%M:%S"),
      _now.strftime("%d/%m/%Y %H:%M")
    ]
    _dlg = Gtk.Dialog(title="Date and Time", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _combo = Gtk.ComboBoxText()
    for _s in _samples:
      _combo.append_text(_s)
    _combo.set_active(0)
    _dlg.get_content_area().pack_start(_combo, False, False, 6)
    _dlg.show_all()
    if _dlg.run() == Gtk.ResponseType.OK:
      _chosen = _combo.get_active_text()
      if _chosen:
        _start_pos, _end_pos = self._get_model_selection()
        _ins_p, _ins_o = self._model.delete_range(*(_start_pos + _end_pos))
        _new_pos = self._model.insert_text(_ins_p, _ins_o, _chosen, self._pending_style)
        self._sync_view_from_model(_new_pos, _new_pos)
    _dlg.destroy()

  def _on_font_dialog(self, _widget):
    #  Open the GTK FontChooserDialog and apply family, size, bold, and italic to the selection.
    _dlg = Gtk.FontChooserDialog(title="Font", parent=self)
    _style = self._active_style()
    _desc_str = "%s %s%s%g" % (
      _style.font, "Bold " if _style.bold else "", "Italic " if _style.italic else "", _style.size
    )
    _dlg.set_font(_desc_str)
    if _dlg.run() == Gtk.ResponseType.OK:
      _fd = _dlg.get_font_desc()
      if _fd is not None:
        _fam = _fd.get_family() or _style.font
        _sz = float(_fd.get_size()) / float(Pango.SCALE)
        _bold = _fd.get_weight() >= Pango.Weight.BOLD
        _italic = _fd.get_style() != Pango.Style.NORMAL
        _start_pos, _end_pos = self._get_model_selection()
        if _start_pos != _end_pos:
          self._model.push_undo(_start_pos)
          self._model.apply_run_style(*(_start_pos + _end_pos), font=_fam, size=_sz, bold=_bold, italic=_italic)
          self._sync_view_from_model(_start_pos, _end_pos)
        else:
          _style.font, _style.size, _style.bold, _style.italic = _fam, _sz, _bold, _italic
          self._pending_style = _style
          self._sync_toolbar_to_cursor()
    _dlg.destroy()

  def _on_format_numbering_dialog(self, _widget):
    #  Configure list style and starting sequence number on the selected paragraphs.
    _start_pos, _end_pos = self._get_model_selection()
    _para = self._model.paragraphs[_start_pos[0]]
    _dlg = Gtk.Dialog(title="Numbering", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _box = _dlg.get_content_area()
    _styles = [("none", "None"), ("bullet", "Bullet"), ("dec", "1, 2, 3"),
               ("lcltr", "a, b, c"), ("ucltr", "A, B, C"), ("lcrm", "i, ii, iii"), ("ucrm", "I, II, III")]
    _combo = Gtk.ComboBoxText()
    for _idx, (_code, _label) in enumerate(_styles):
      _combo.append_text(_label)
      if _code == _para.list_style:
        _combo.set_active(_idx)
    if _combo.get_active() < 0:
      _combo.set_active(2)
    _spin = Gtk.SpinButton.new_with_range(1, 9999, 1)
    _spin.set_value(_para.list_start)
    _box.pack_start(Gtk.Label(label="Style:"), False, False, 4)
    _box.pack_start(_combo, False, False, 4)
    _box.pack_start(Gtk.Label(label="Start at:"), False, False, 4)
    _box.pack_start(_spin, False, False, 4)
    _dlg.show_all()
    if _dlg.run() == Gtk.ResponseType.OK:
      _chosen_code = _styles[_combo.get_active()][0]
      _start_num = _spin.get_value_as_int()
      self._model.push_undo(_start_pos)
      self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _list_style=_chosen_code, _list_start=_start_num)
      self._sync_view_from_model(_start_pos, _end_pos)
    _dlg.destroy()

  def _on_paragraph_dialog(self, _widget):
    #  Configure paragraph justification via a modal dialog.
    _start_pos, _end_pos = self._get_model_selection()
    _para = self._model.paragraphs[_start_pos[0]]
    _dlg = Gtk.Dialog(title="Paragraph", parent=self, flags=Gtk.DialogFlags.MODAL)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _aligns = [("left", "Left"), ("center", "Center"), ("right", "Right"), ("justify", "Justified")]
    _combo = Gtk.ComboBoxText()
    for _idx, (_code, _label) in enumerate(_aligns):
      _combo.append_text(_label)
      if _code == _para.align:
        _combo.set_active(_idx)
    _dlg.get_content_area().pack_start(_combo, False, False, 6)
    _dlg.show_all()
    if _dlg.run() == Gtk.ResponseType.OK:
      self._model.push_undo(_start_pos)
      self._model.apply_paragraph_style(_start_pos[0], _end_pos[0], _align=_aligns[_combo.get_active()][0])
      self._sync_view_from_model(_start_pos, _end_pos)
    _dlg.destroy()

  def _on_about_dialog(self, _widget):
    #  Display the About dialog with program version and license details.
    _dlg = Gtk.AboutDialog(transient_for=self, modal=True)
    _dlg.set_program_name(NAME)
    _dlg.set_version(VERSION)
    _dlg.set_comments("Preserving the memory of WordPad.")
    _dlg.set_license_type(Gtk.License.GPL_3_0)
    _dlg.run()
    _dlg.destroy()

  def _on_print(self, _widget):
    #  Paginate and print the styled document model using Gtk.PrintOperation and PangoCairo.
    _operation = Gtk.PrintOperation()
    _pages = []

    def _escape_markup(_text):
      #  Strip invalid XML control characters and escape XML entities for Pango markup.
      _clean_chars = []
      for _char in _text:
        _code = ord(_char)
        if _code >= 32 or _char in (u"\t", u"\n"):
          _clean_chars.append(_char)
      _clean = u"".join(_clean_chars)
      _escaped = (
        _clean.replace(u"&", u"&amp;")
        .replace(u"<", u"&lt;")
        .replace(u">", u"&gt;")
        .replace(u'"', u"&quot;")
        .replace(u"'", u"&apos;")
      )
      _result = _escaped
      return _result

    def _build_run_markup(_run, _text, _allow_underline=True):
      #  Wrap a text segment in a Pango <span> tag matching the _text_run's style attributes.
      _use_underline = _run.underline and _allow_underline
      _attrs = [
        u'font_family="' + _escape_markup(_run.font) + u'"',
        u'size="' + format(int(round(_run.size * Pango.SCALE)), "d") + u'"',
        u'weight="' + (u"bold" if _run.bold else u"normal") + u'"',
        u'style="' + (u"italic" if _run.italic else u"normal") + u'"',
        u'underline="' + (u"single" if _use_underline else u"none") + u'"'
      ]
      if _run.rgba is not None:
        _hex_color = u"#%02x%02x%02x" % (
          int(round(_run.rgba[0] * 255)),
          int(round(_run.rgba[1] * 255)),
          int(round(_run.rgba[2] * 255))
        )
        _attrs.append(u'foreground="' + _hex_color + u'"')
      _result = u"<span " + u" ".join(_attrs) + u">" + _escape_markup(_text) + u"</span>"
      return _result

    def _create_paragraph_layout(_context, _para_index, _page_width):
      #  Create a configured Pango.Layout for a single paragraph including list markers and alignment.
      _para = self._model.paragraphs[_para_index]
      _layout = _context.create_pango_layout()
      _layout.set_wrap(Pango.WrapMode.WORD_CHAR)
      _layout.set_width(int(max(1.0, _page_width) * Pango.SCALE))

      #  Map model alignment names to Pango.Alignment constants.
      _align_map = {
        "left": Pango.Alignment.LEFT,
        "center": Pango.Alignment.CENTER,
        "right": Pango.Alignment.RIGHT,
        "justify": Pango.Alignment.LEFT
      }
      _layout.set_alignment(_align_map.get(_para.align, Pango.Alignment.LEFT))
      _layout.set_justify(_para.align == "justify")

      #  Configure hanging indentation so line 1 starts at x=0 and wrapped lines indent 36pt.
      _marker = self._model.format_list_marker(_para_index)
      if _para.list_style != "none" and len(_marker) > 0:
        _tabs = Pango.TabArray.new(1, True)
        _tabs.set_tab(0, Pango.TabAlign.LEFT, 36)
        _layout.set_tabs(_tabs)
        _layout.set_indent(-36 * Pango.SCALE)

      #  Assemble Pango markup from the optional list marker and all formatted text runs.
      _chunks = []
      if len(_marker) > 0:
        _marker_run = _para.runs[0] if _para.runs else self._model.style_at(_para_index, 0)
        _chunks.append(_build_run_markup(_marker_run, _marker, False))
      if _para.runs:
        for _run in _para.runs:
          if len(_run.text) > 0:
            _chunks.append(_build_run_markup(_run, _run.text, True))
      else:
        #  Insert an un-underlined space on empty paragraphs so Pango reserves normal line height.
        _empty_run = self._model.style_at(_para_index, 0)
        _chunks.append(_build_run_markup(_empty_run, u" ", False))

      #  Pass markup without an explicit length so PyGObject computes the UTF-8 byte count.
      _layout.set_markup(u"".join(_chunks))
      _result = _layout
      return _result

    def _begin_print(_op, _context):
      #  Pre-measure every paragraph layout in print units and group them into pages.
      _cr = _context.get_cairo_context()
      _page_width = float(_context.get_width())
      _page_height = float(_context.get_height())
      _current_page = []
      _cursor_y = 0.0

      for _para_index in range(len(self._model.paragraphs)):
        _layout = _create_paragraph_layout(_context, _para_index, _page_width)
        PangoCairo.update_layout(_cr, _layout)
        _, _logical_rect = _layout.get_extents()
        _para_height = float(_logical_rect.height) / float(Pango.SCALE)

        #  Start a new page when adding this paragraph would exceed the printable page height.
        if _current_page and (_cursor_y + _para_height) > _page_height:
          _pages.append(_current_page)
          _current_page = []
          _cursor_y = 0.0

        _current_page.append((_layout, _cursor_y))
        _cursor_y += _para_height

      if _current_page:
        _pages.append(_current_page)
      if not _pages:
        _pages.append([])
      _op.set_n_pages(len(_pages))

    def _draw_page(_op, _context, _page_number):
      #  Render all pre-laid-out paragraphs assigned to _page_number onto the Cairo context.
      _cr = _context.get_cairo_context()
      if 0 <= _page_number < len(_pages):
        for _layout, _pos_y in _pages[_page_number]:
          _cr.save()
          _cr.move_to(0.0, _pos_y)
          PangoCairo.update_layout(_cr, _layout)
          PangoCairo.show_layout(_cr, _layout)
          _cr.restore()

    _operation.connect("begin-print", _begin_print)
    _operation.connect("draw-page", _draw_page)
    _print_res = _operation.run(Gtk.PrintOperationAction.PRINT_DIALOG, self)
    if _print_res == Gtk.PrintOperationResult.ERROR:
      _err = _operation.get_error()
      _msg = _err.message if _err is not None else "Unknown print error."
      _dlg = Gtk.MessageDialog(
        transient_for=self, modal=True, message_type=Gtk.MessageType.ERROR,
        buttons=Gtk.ButtonsType.OK, text="Print Error"
      )
      _dlg.format_secondary_text(_msg)
      _dlg.run()
      _dlg.destroy()

  def _update_title(self):
    #  Show the base filename (or Untitled) and an asterisk when unsaved changes exist.
    _base = os.path.basename(self._current_file) if self._current_file else "Untitled"
    _star = "*" if self._model.modified else ""
    self.set_title(_star + _base + " - " + NAME)

  def _confirm_discard(self):
    #  Prompt the user to save, discard, or cancel when closing or replacing a modified document.
    _result = True
    if self._model.modified:
      _dlg = Gtk.MessageDialog(
        transient_for=self, modal=True, message_type=Gtk.MessageType.QUESTION,
        buttons=Gtk.ButtonsType.NONE, text="Save changes to document before closing?"
      )
      _dlg.add_buttons(
        "Close without Saving", Gtk.ResponseType.NO,
        Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
        Gtk.STOCK_SAVE, Gtk.ResponseType.YES
      )
      _resp = _dlg.run()
      _dlg.destroy()
      if _resp == Gtk.ResponseType.YES:
        self._on_save(None)
        _result = not self._model.modified
      elif _resp != Gtk.ResponseType.NO:
        _result = False
    return _result

  def _on_new(self, _widget):
    #  Reset the workspace to a blank document after confirming any unsaved changes.
    if self._confirm_discard():
      self._model.clear()
      self._current_file = None
      self._pending_style = None
      self._sync_view_from_model((0, 0), (0, 0))
      self._textview.grab_focus()  # Set focus to the text view.


  def _on_open(self, _widget):
    #  Reset workspace (matching original v0.2 behavior) and open a chosen RTF or text file.
    if not self._confirm_discard():
      return
    self._model.clear()
    self._current_file = None
    self._sync_view_from_model((0, 0), (0, 0))
    _dlg = Gtk.FileChooserDialog(title="Open", parent=self, action=Gtk.FileChooserAction.OPEN)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OPEN, Gtk.ResponseType.OK)
    if _dlg.run() == Gtk.ResponseType.OK:
      self._load_file(_dlg.get_filename())
    _dlg.destroy()

  def _on_save(self, _widget):
    #  Save directly to _current_file if known, otherwise fall back to Save As.
    if self._current_file:
      self._save_to_path(self._current_file)
    else:
      self._on_save_as(_widget)

  def _on_save_as(self, _widget):
    #  Prompt for an output filename (defaulting to .rtf when no extension is given).
    _dlg = Gtk.FileChooserDialog(title="Save As", parent=self, action=Gtk.FileChooserAction.SAVE)
    _dlg.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_SAVE, Gtk.ResponseType.OK)
    _dlg.set_do_overwrite_confirmation(True)
    if _dlg.run() == Gtk.ResponseType.OK:
      _path = _dlg.get_filename()
      if _path and "." not in os.path.basename(_path):
        _path += ".rtf"
      self._save_to_path(_path)
    _dlg.destroy()

  def _on_window_delete(self, _widget, _event):
    #  Intercept window close button and abort quit if user cancels unsaved-changes prompt.
    if self._confirm_discard():
      Gtk.main_quit()
      _result = False
    else:
      _result = True
    return _result

  def _on_quit(self, _widget):
    #  Handle File -> Exit menu activation.
    if self._confirm_discard():
      Gtk.main_quit()

  def _serialize_rtf(self):
    #  Serialize self._model directly into RTF with WordPad-compatible \pn list metadata.
    _fonts = [self._model.default_font]
    _colors = []
    for _para in self._model.paragraphs:
      for _run in _para.runs:
        if _run.font not in _fonts:
          _fonts.append(_run.font)
        if _run.rgba is not None and _run.rgba not in _colors:
          _colors.append(_run.rgba)
    _ftbl = "".join("{\\f%d\\fnil %s;}" % (_i, _f) for _i, _f in enumerate(_fonts))
    _ctbl = ";" + "".join(
      "\\red%d\\green%d\\blue%d;" % (int(_c[0] * 255), int(_c[1] * 255), int(_c[2] * 255))
      for _c in _colors
    )
    _out = ["{\\rtf1\\ansi\\deff0{\\fonttbl" + _ftbl + "}{\\colortbl" + _ctbl + "}"]
    _align_map = {"left": "\\ql", "center": "\\qc", "right": "\\qr", "justify": "\\qj"}
    _pn_map = {
      "bullet": "\\pnlvlblt{\\pntxtb\\'B7}",
      "dec": "\\pnlvlbody\\pndec{\\pntxta.}",
      "lcltr": "\\pnlvlbody\\pnlcltr{\\pntxta.}",
      "ucltr": "\\pnlvlbody\\pnucltr{\\pntxta.}",
      "lcrm": "\\pnlvlbody\\pnlcrm{\\pntxta.}",
      "ucrm": "\\pnlvlbody\\pnucrm{\\pntxta.}"
    }
    for _p_idx, _para in enumerate(self._model.paragraphs):
      _out.append("\\pard" + _align_map.get(_para.align, "\\ql"))
      if _para.list_style != "none":
        _marker_txt = self._model.format_list_marker(_p_idx).strip()
        _marker_rtf = "\\'B7" if _para.list_style == "bullet" else _marker_txt
        _pn_ctrl = _pn_map.get(_para.list_style, "\\pnlvlbody\\pndec{\\pntxta.}")
        _start_num = max(1, int(_para.list_start))
        _out.append(
          "\\fi-360\\li720{\\*\\pn%s\\pnstart%d\\pnindent360}{\\pntext %s\\tab}"
          % (_pn_ctrl, _start_num, _marker_rtf)
        )
      for _run in _para.runs:
        _f_idx = _fonts.index(_run.font)
        _c_idx = (_colors.index(_run.rgba) + 1) if _run.rgba is not None else 0
        _esc = "".join(
          "\\u%d?" % ord(_ch) if ord(_ch) > 127
          else _ch.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")
          for _ch in _run.text
        )
        _out.append("{\\f%d\\fs%d\\cf%d%s%s%s %s}" % (
          _f_idx, int(round(_run.size * 2)), _c_idx,
          "\\b" if _run.bold else "", "\\i" if _run.italic else "", "\\ul" if _run.underline else "", _esc
        ))
      if _p_idx < len(self._model.paragraphs) - 1:
        _out.append("\\par\n")
    _out.append("}")
    _result = "".join(_out)
    return _result

  def _parse_rtf_pn_group(self, _group_body):
    #  Extract (list_style, list_start) from an RTF \pn or \*\pn group (None if \pnlvlcont).
    import re
    if re.search(r"\\pnlvlcont\b", _group_body):
      return (None, 1)
    _style = "dec"
    if re.search(r"\\pnlvlblt\b", _group_body):
      _style = "bullet"
    elif re.search(r"\\pnlcltr\b", _group_body):
      _style = "lcltr"
    elif re.search(r"\\pnucltr\b", _group_body):
      _style = "ucltr"
    elif re.search(r"\\pnlcrm\b", _group_body):
      _style = "lcrm"
    elif re.search(r"\\pnucrm\b", _group_body):
      _style = "ucrm"
    elif re.search(r"\\pndec\b", _group_body):
      _style = "dec"
    _sm = re.search(r"\\pnstart(\d+)", _group_body)
    _start = max(1, int(_sm.group(1))) if _sm else 1
    _result = (_style, _start)
    return _result

  def _infer_list_from_pntext(self, _group_body):
    #  Infer (list_style, list_start) from a fallback {\pntext ...} group (None if empty).
    import re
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
      _result = ("bullet", 1)
    return _result

  def _extract_rtf_group(self, _text, _open_brace_idx):
    #  Return the raw substring inside balanced braces starting at _open_brace_idx.
    _depth = 0
    _i = _open_brace_idx
    _n = len(_text)
    while _i < _n:
      _c = _text[_i]
      if _c == "\\":
        _i += 2
        continue
      elif _c == "{":
        _depth += 1
      elif _c == "}":
        _depth -= 1
        if _depth == 0:
          return _text[_open_brace_idx + 1:_i]
      _i += 1
    return _text[_open_brace_idx + 1:]

  def _deserialize_rtf(self, _raw_bytes):
    #  Parse RTF groups, font/color tables, numbered/bulleted lists, and runs into self._model.
    import re
    _text = _raw_bytes.decode("cp1252", errors="replace")
    _font_map = {0: self._model.default_font}
    for _m in re.finditer(r"\\f(\d+)\\[a-zA-Z0-9]+\s*([^;{}]+);", _text):
      _font_map[int(_m.group(1))] = _m.group(2).strip()
    _color_map = {0: None}
    _cm = re.search(r"\{\\colortbl\s*;([^}]*)\}", _text)
    if _cm:
      _idx = 1
      for _entry in _cm.group(1).split(";"):
        _rgb = re.search(r"\\red(\d+)\\green(\d+)\\blue(\d+)", _entry)
        if _rgb:
          _color_map[_idx] = (
            round(int(_rgb.group(1)) / 255.0, 4),
            round(int(_rgb.group(2)) / 255.0, 4),
            round(int(_rgb.group(3)) / 255.0, 4),
            1.0
          )
        _idx += 1

    self._model.clear()
    _state = {
      "font": self._model.default_font, "size": self._model.default_size,
      "bold": False, "italic": False, "underline": False, "rgba": None,
      "align": "left", "list_style": "none", "skip": False
    }
    _stack = []
    _has_explicit_pn = False
    _i = 0
    _n = len(_text)
    while _i < _n:
      _ch = _text[_i]
      if _ch == "{":
        _brace_pos = _i
        _stack.append(dict(_state))
        _i += 1
        if _text[_i:_i + 2] == "\\*":
          _pn_m = re.match(r"\\\*\\pn\b", _text[_i:_i + 10])
          if _pn_m:
            _grp = self._extract_rtf_group(_text, _brace_pos)
            _lstyle, _lstart = self._parse_rtf_pn_group(_grp)
            if _lstyle is not None:
              self._model.paragraphs[-1].list_style = _lstyle
              self._model.paragraphs[-1].list_start = _lstart
            _has_explicit_pn = True
          _state["skip"] = True
        else:
          _gm = re.match(r"\\(fonttbl|colortbl|stylesheet|info|pict|pntext|pn)\b", _text[_i:_i + 20])
          if _gm:
            _gname = _gm.group(1)
            if _gname == "pn":
              _grp = self._extract_rtf_group(_text, _brace_pos)
              _lstyle, _lstart = self._parse_rtf_pn_group(_grp)
              if _lstyle is not None:
                self._model.paragraphs[-1].list_style = _lstyle
                self._model.paragraphs[-1].list_start = _lstart
              _has_explicit_pn = True
            elif _gname == "pntext" and not _has_explicit_pn:
              _grp = self._extract_rtf_group(_text, _brace_pos)
              _lstyle, _lstart = self._infer_list_from_pntext(_grp)
              if _lstyle is not None:
                self._model.paragraphs[-1].list_style = _lstyle
                self._model.paragraphs[-1].list_start = _lstart
            _state["skip"] = True
      elif _ch == "}":
        if _stack:
          _state = _stack.pop()
        _i += 1
      elif _ch == "\\":
        _i += 1
        if _i >= _n:
          break
        if _text[_i] in ("\\", "{", "}"):
          if not _state["skip"]:
            self._append_rtf_char(_text[_i], _state)
          _i += 1
        elif _text[_i] == "'":
          _hex = _text[_i + 1:_i + 3]
          _i += 3
          if not _state["skip"] and len(_hex) == 2:
            self._append_rtf_char(bytearray([int(_hex, 16)]).decode("cp1252", errors="replace"), _state)
        else:
          _wm = re.match(r"([a-zA-Z]+)(-?\d+)? ?", _text[_i:])
          if _wm:
            _word, _param = _wm.group(1), _wm.group(2)
            _i += len(_wm.group(0))
            if not _state["skip"]:
              if _word == "par":
                _has_explicit_pn = False
              self._apply_rtf_word(_word, _param, _state, _font_map, _color_map)
          else:
            _i += 1
      elif _ch in ("\r", "\n"):
        _i += 1
      else:
        if not _state["skip"]:
          self._append_rtf_char(_ch, _state)
        _i += 1
    self._model.modified = False

  def _append_rtf_char(self, _ch, _state):
    #  Append a single decoded RTF character to the active paragraph in self._model.
    _para = self._model.paragraphs[-1]
    _para.align = _state["align"]
    _run = _text_run(
      _ch, _state["font"], _state["size"], _state["bold"],
      _state["italic"], _state["underline"], _state["rgba"]
    )
    _para.runs.append(_run)
    _para.normalize_runs()

  def _apply_rtf_word(self, _word, _param, _state, _font_map, _color_map):
    #  Update active RTF parser state or emit paragraph breaks and Unicode characters.
    _val = int(_param) if _param is not None else None
    if _word == "par":
      self._model.paragraphs.append(_paragraph(_state["align"], "none", 1, []))
    elif _word == "tab":
      self._append_rtf_char(u"\t", _state)
    elif _word == "u" and _val is not None:
      _code = _val + 65536 if _val < 0 else _val
      self._append_rtf_char(_unichr(_code), _state)
    elif _word == "pard":
      _state["align"] = "left"
    elif _word in ("ql", "qc", "qr", "qj"):
      _state["align"] = {"ql": "left", "qc": "center", "qr": "right", "qj": "justify"}[_word]
    elif _word == "b":
      _state["bold"] = (_val != 0)
    elif _word == "i":
      _state["italic"] = (_val != 0)
    elif _word == "ul":
      _state["underline"] = (_val != 0)
    elif _word == "ulnone":
      _state["underline"] = False
    elif _word == "f" and _val is not None:
      _state["font"] = _font_map.get(_val, self._model.default_font)
    elif _word == "fs" and _val is not None:
      _state["size"] = max(1.0, _val / 2.0)
    elif _word == "cf" and _val is not None:
      _state["rgba"] = _color_map.get(_val, None)

  def _load_file(self, _path):
    #  Load an RTF or UTF-8 plain-text file into self._model and sync the view.
    with open(_path, "rb") as _fh:
      _raw = _fh.read()
    if _raw.lstrip().startswith(b"{\\rtf"):
      self._deserialize_rtf(_raw)
    else:
      self._model.clear()
      self._model.insert_text(0, 0, _raw.decode("utf-8", errors="replace"))
      self._model.modified = False
    self._current_file = _path
    self._sync_view_from_model((0, 0), (0, 0))
    self._textview.grab_focus()

  def _save_to_path(self, _path):
    #  Write the document model to disk as RTF or UTF-8 plain text.
    if _path.lower().endswith(".rtf"):
      _data = self._serialize_rtf()
    else:
      _data = u"\n".join(_p.plain_text() for _p in self._model.paragraphs)
    _bytes = _data.encode("utf-8") if isinstance(_data, _unicode) else _data
    with open(_path, "wb") as _fh:
      _fh.write(_bytes)
    self._current_file = _path
    self._model.modified = False
    self._update_title()

#
#-- Program entry point.
#

def _main():
  #  Parse command-line options and launch the GTK3 application window.
  signal.signal(signal.SIGINT, signal.SIG_DFL)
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
  _win = _py_pad(_target)
  _win.show_all()
  _win._textview.grab_focus()
  Gtk.main()

if __name__ == "__main__":
  _main()


