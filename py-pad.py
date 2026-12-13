#!/usr/bin/env python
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
#  11 Dec 26   0.3   - Added formatting toolbar - MT
#                    - Added support for numbered and unnumbered lists - MT
#                    - Can set initial value for numbered lists - MT
#                    - Only display base name in title bar - MT
#
#
#  To Do:            -
#

import os, sys, signal
import cairo
import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, GLib, GdkPixbuf, Pango

NAME = "py-pad"
VERSION = "0.3"
DEFAULT_WIDTH = 900
DEFAULT_HEIGHT = 750
PAGE_WIDTH = 680
PAGE_HEIGHT = 900
TOP_MARGIN = 50
BOTTOM_MARGIN = 50
LEFT_MARGIN = 50
RIGHT_MARGIN = 50
DEFAULT_FONT = "Sans 11"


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
#-- RTF editor class.
#

class _rtf_editor(Gtk.Window):

  def __init__(self, _initial_file=None):
    #  Initialize the main editor window, menu bar, toolbar, and document sheet.
    super(_rtf_editor, self).__init__(title="Untitled - " + NAME)
    self.set_default_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)
    self._current_file = None  # Track active file path on disk (None if unsaved).
    self._dialog_open = False  # Guard flag to preserve selection highlight while modal dialogs run.
    self._loading_file = False  # Guard flag to suppress tag inheritance during file deserialization.
    self._current_font_desc = Pango.FontDescription.from_string(DEFAULT_FONT)
    self._current_rgba = Gdk.RGBA(0.0, 0.0, 0.0, 1.0)

    _main_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)  # Primary vertical layout.
    self.add(_main_vbox)

    _menubar = self._create_menubar()  # Build classic GTK 3 menu bar.
    _main_vbox.pack_start(_menubar, False, False, 0)

    _toolbar = self._create_toolbar()  # Build quick-action toolbar.
    _main_vbox.pack_start(_toolbar, False, False, 0)

    _format_toolbar_slot = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)  # Reserve top slot.
    _main_vbox.pack_start(_format_toolbar_slot, False, False, 0)

    _scrolled_window = Gtk.ScrolledWindow()  # Provide scrollbars when sheet exceeds viewport.
    _scrolled_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
    _scrolled_window.set_propagate_natural_width(False)  # Allow window to shrink narrower than PAGE_WIDTH.
    self._scrolled_window = _scrolled_window
    _main_vbox.pack_start(_scrolled_window, True, True, 0)

    self._apply_css()  # Register screen-level CSS before instantiating themed widgets.
    _canvas_backdrop = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)  # Paint grey desk backdrop cleanly.
    _canvas_backdrop.get_style_context().add_class("desk-backdrop")
    self._scrolled_window.add(_canvas_backdrop)

    self._textview = Gtk.TextView()  # Fixed-width editable document sheet.
    self._textview.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)  # Wrap at word boundaries, breaking long words.
    self._textview.set_left_margin(LEFT_MARGIN)
    self._textview.set_right_margin(RIGHT_MARGIN)
    self._textview.set_top_margin(TOP_MARGIN)
    self._textview.set_bottom_margin(BOTTOM_MARGIN)
    self._textview.set_halign(Gtk.Align.CENTER)
    self._textview.set_size_request(PAGE_WIDTH, PAGE_HEIGHT)
    self._textbuffer = self._textview.get_buffer()
    self._textview.connect("focus-in-event", self._on_textview_focus_in)
    self._textview.connect("key-press-event", self._on_textview_key_press)

    _canvas_backdrop.pack_start(self._textview, True, True, 0)

    self._setup_text_tags()  # Create reusable Pango and GTK formatting tags.
    _format_toolbar = self._create_format_toolbar()  # Build WordPad-style font and size toolbar.
    _format_toolbar_slot.pack_start(_format_toolbar, False, False, 0)

    self._textbuffer.connect("insert-text", self._on_before_insert_text)
    self._textbuffer.connect_after("insert-text", self._on_insert_text)
    self._textbuffer.connect("apply-tag", self._on_buffer_tag_changed)

    self._syncing_toolbar = False  # Guard flag to prevent feedback loops during toolbar sync.
    self._pending_style_tags = {}  # Map character style tags to True/False for empty-cursor typing.
    self._pending_font_family = None  # Queued font family name for empty-cursor typing.
    self._pending_font_points = None  # Queued font size in points for empty-cursor typing.
    self._pending_rgba = None  # Queued Gdk.RGBA foreground colour for empty-cursor typing.
    self._inserting_text = False  # Guard flag so insert-text caret advances keep pending overrides.
    self._textbuffer.connect_after("mark-set", self._on_buffer_mark_set)
    self._textbuffer.connect("remove-tag", self._on_buffer_tag_changed)
    self.connect("delete-event", self._on_delete_event)
    self._textview.grab_focus()  # Place initial keyboard focus on the document sheet instead of the toolbar.

    if _initial_file:
      self._load_file(_initial_file)  # Load document specified on the command line.


  def _apply_css(self):
    #  Inject screen-wide CSS to style the desk backdrop, toolbar separator, and sheet defaults.
    _font_desc = Pango.FontDescription.from_string(DEFAULT_FONT)
    _family = _font_desc.get_family() or "Sans"
    _points = (_font_desc.get_size() / float(Pango.SCALE)) if _font_desc.get_size() > 0 else 12.0
    _css_bytes = (
      ".desk-backdrop {\n"
      "  background-color: #e0e0e0;\n"
      "}\n"
      "toolbar separator {\n"
      "  min-width: 1px;\n"
      "  margin-left: 6px;\n"
      "  margin-right: 6px;\n"
      "  margin-top: 4px;\n"
      "  margin-bottom: 4px;\n"
      "  background-color: #b0b0b0;\n"
      "}\n"
      "textview {\n"
      "  background-color: #ffffff;\n"
      "  color: #000000;\n"
      "  font-family: \"" + _family + "\";\n"
      "  font-size: " + format(_points, "g") + "pt;\n"
      "}\n"
      "textview text selection,\n"
      "textview:backdrop text selection {\n"
      "  background-color: @theme_selected_bg_color;\n"
      "  color: @theme_selected_fg_color;\n"
      "}\n"
    ).encode("utf-8")

    _css_provider = Gtk.CssProvider()
    _css_provider.load_from_data(_css_bytes)
    Gtk.StyleContext.add_provider_for_screen(
      Gdk.Screen.get_default(),
      _css_provider,
      Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
    )


  def _setup_text_tags(self):
    #  Create reusable Gtk.TextTag instances for character styles, alignment, and focus preservation.
    self._tag_bold = self._textbuffer.create_tag("bold", weight=Pango.Weight.BOLD)
    self._tag_italic = self._textbuffer.create_tag("italic", style=Pango.Style.ITALIC)
    self._tag_underline = self._textbuffer.create_tag("underline", underline=Pango.Underline.SINGLE)
    self._tag_left = self._textbuffer.create_tag("left", justification=Gtk.Justification.LEFT)
    self._tag_center = self._textbuffer.create_tag("center", justification=Gtk.Justification.CENTER)
    self._tag_right = self._textbuffer.create_tag("right", justification=Gtk.Justification.RIGHT)
    self._tag_justify = self._textbuffer.create_tag("justify", justification=Gtk.Justification.FILL)

    _style_context = self._textview.get_style_context()
    _found_bg, _bg_rgba = _style_context.lookup_color("theme_selected_bg_color")
    _found_fg, _fg_rgba = _style_context.lookup_color("theme_selected_fg_color")
    if not _found_bg:
      _bg_rgba = Gdk.RGBA(0.21, 0.52, 0.89, 1.0)  # Fallback selection background blue.
    if not _found_fg:
      _fg_rgba = Gdk.RGBA(1.0, 1.0, 1.0, 1.0)  # Fallback selection foreground white.
    self._tag_highlight = self._textbuffer.create_tag(
      "sel_highlight", background_rgba=_bg_rgba, foreground_rgba=_fg_rgba
    )

    if sys.version_info[0] < 3:
      _bullet = unichr(0x2022)
    else:
      _bullet = chr(0x2022)

    self._list_choices = (
      ("none", "No List"),
      ("bullet", "Bullet List (" + _bullet + ")"),
      ("dec", "Numbered List (1, 2, 3)"),
      ("lcltr", "Lowercase Letters (a, b, c)"),
      ("ucltr", "Uppercase Letters (A, B, C)"),
      ("lcrm", "Lowercase Roman (i, ii, iii)"),
      ("ucrm", "Uppercase Roman (I, II, III)"),
    )

    self._list_tags = {}  # Map active list style keys to hanging-indent Gtk.TextTag instances.
    self._tag_list_marker = self._textbuffer.create_tag("list_marker", editable=False)
    for _style_key, _style_label in self._list_choices:
      if _style_key != "none":
        self._list_tags[_style_key] = self._textbuffer.create_tag(
          None, left_margin=LEFT_MARGIN, indent=-24
        )


  def _on_textview_key_press(self, _widget, _event):
    #  Continue or exit active list formatting when Return is pressed inside a list item.
    _handled = False
    if _event.keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter) and not self._textbuffer.get_has_selection():
      _insert_mark = self._textbuffer.get_insert()
      _cursor_iter = self._textbuffer.get_iter_at_mark(_insert_mark)
      _line_num = _cursor_iter.get_line()
      _line_start = self._textbuffer.get_iter_at_line(_line_num)
      _active_style = self._get_paragraph_list_style(_line_start)

      if _active_style != "none":
        _line_end = _line_start.copy()
        if not _line_end.ends_line():
          _line_end.forward_to_line_end()
        _line_text = self._textbuffer.get_text(_line_start, _line_end, False)
        if sys.version_info[0] < 3:
          if isinstance(_line_text, str):
            _line_text = _line_text.decode("utf-8", errors="replace")
          _bullet = unichr(0x2022)
        else:
          _bullet = chr(0x2022)
        _is_empty_item = False
        if _active_style == "bullet":
          _is_empty_item = (_line_text.strip() in (_bullet, ""))
        else:
          _dot_pos = _line_text.find(". ")
          if _dot_pos == -1 and _line_text.endswith("."):
            _dot_pos = len(_line_text) - 1
          if 0 < _dot_pos <= 12 and _line_text[:_dot_pos].isalnum():
            _body_after = _line_text[_dot_pos + 1:].strip()
            _is_empty_item = (len(_body_after) == 0)

        self._inserting_text = True
        try:
          if _is_empty_item:
            self._strip_list_prefix(_line_start, _active_style)
            _line_start = self._textbuffer.get_iter_at_line(_line_num)
            _line_end = _line_start.copy()
            if not _line_end.ends_line():
              _line_end.forward_to_line_end()
            for _list_tag in self._list_tags.values():
              self._textbuffer.remove_tag(_list_tag, _line_start, _line_end)
            if _line_num + 1 < self._textbuffer.get_line_count():
              self._renumber_list_block(_line_num + 1)
          else:
            self._textbuffer.insert(_cursor_iter, "\n")
            _new_line_num = _line_num + 1
            _new_start = self._textbuffer.get_iter_at_line(_new_line_num)
            _next_marker = self._format_list_marker(_active_style, 1)
            self._textbuffer.insert(_new_start, _next_marker)
            self._apply_marker_protection(_new_line_num, len(_next_marker))

            _new_start = self._textbuffer.get_iter_at_line(_new_line_num)
            _new_end = _new_start.copy()
            if not _new_end.ends_line():
              _new_end.forward_to_line_end()
            self._textbuffer.apply_tag(self._list_tags[_active_style], _new_start, _new_end)

            if _active_style != "bullet":
              self._renumber_list_block(_new_line_num)
              _after_line = self._textbuffer.get_iter_at_line(_new_line_num)
              _after_line.forward_to_line_end()
              self._textbuffer.place_cursor(_after_line)
        finally:
          self._inserting_text = False
        self._sync_format_toolbar()
        _handled = True

    _result = _handled
    return _result


  def _on_before_insert_text(self, _buffer, _location, _text, _byte_length):
    #  Flag active text insertion so mark-set preserves pending empty-cursor style overrides.
    self._inserting_text = True


  def _on_insert_text(self, _buffer, _location, _text, _byte_length):
    #  Propagate preceding formatting tags and apply any pending empty-cursor overrides.
    try:
      if not self._loading_file and len(_text) > 0:
        _char_length = len(_text)
        _end_iter = _location.copy()
        _start_iter = _location.copy()
        _start_iter.backward_chars(_char_length)

        _default_family, _default_points = self._get_default_font_info()
        _inherited_family = _default_family
        _inherited_points = _default_points

        _probe_iter = _start_iter.copy()
        if _probe_iter.get_offset() > 0:
          _probe_iter.backward_char()  # Sample character immediately preceding newly typed text.
          for _tag in _probe_iter.get_tags():
            if _tag not in (self._tag_highlight, self._tag_list_marker):
              _buffer.apply_tag(_tag, _start_iter, _end_iter)
              if _tag.get_property("family-set") and _tag.get_property("family"):
                _inherited_family = _tag.get_property("family")
              if _tag.get_property("size-set"):
                _inherited_points = _tag.get_property("size") / float(Pango.SCALE)

        if self._pending_font_family is not None or self._pending_font_points is not None:
          _target_family = self._pending_font_family if self._pending_font_family is not None else _inherited_family
          _target_points = self._pending_font_points if self._pending_font_points is not None else _inherited_points
          for _old_tag in _start_iter.get_tags():
            if _old_tag.get_property("family-set") or _old_tag.get_property("size-set"):
              _buffer.remove_tag(_old_tag, _start_iter, _end_iter)  # Replace inherited font tag.
          _font_tag = self._make_font_tag(_target_family, _target_points)
          _buffer.apply_tag(_font_tag, _start_iter, _end_iter)

        if self._pending_rgba is not None:
          for _old_tag in _start_iter.get_tags():
            if _old_tag.get_property("foreground-set"):
              _buffer.remove_tag(_old_tag, _start_iter, _end_iter)  # Replace inherited colour tag.
          _colour_tag = _buffer.create_tag(None, foreground_rgba=self._pending_rgba)
          _buffer.apply_tag(_colour_tag, _start_iter, _end_iter)

        for _style_tag, _should_apply in self._pending_style_tags.items():
          if _should_apply:
            _buffer.apply_tag(_style_tag, _start_iter, _end_iter)
          else:
            _buffer.remove_tag(_style_tag, _start_iter, _end_iter)

        if self._pending_style_tags or self._pending_font_family is not None or self._pending_font_points is not None:
          self._raise_style_tags()  # Keep bold, italic, and underline priority above font tags.
    finally:
      self._inserting_text = False


  def _on_buffer_tag_changed(self, _buffer, _tag, _start_iter, _end_iter):
    #  Mark the document buffer as modified when user-facing formatting tags change.
    if _tag != self._tag_highlight and not self._loading_file and not self._dialog_open:
      if _tag.get_property("name") not in ("gtk-spell-misspelled",):
        _is_format_tag = (
          _tag in (
            self._tag_bold, self._tag_italic, self._tag_underline,
            self._tag_left, self._tag_center, self._tag_right, self._tag_justify,
          )
          or _tag.get_property("family-set")
          or _tag.get_property("size-set")
          or _tag.get_property("foreground-set")
        )
        if _is_format_tag:
          _buffer.set_modified(True)


  def _on_textview_focus_in(self, _widget, _event):
    #  Clear temporary selection highlight tags when the text view regains focus.
    if not self._dialog_open:
      _start_all, _end_all = self._textbuffer.get_bounds()
      self._textbuffer.remove_tag(self._tag_highlight, _start_all, _end_all)
    _result = False
    return _result


  def _confirm_discard_changes(self):
    #  Prompt the user to save unsaved changes before closing or replacing the active document.
    _result = True
    if self._textbuffer.get_modified():
      _document_name = os.path.basename(self._current_file) if self._current_file else "Untitled"
      _dialog = Gtk.MessageDialog(
        transient_for=self,
        modal=True,
        message_type=Gtk.MessageType.WARNING,
        buttons=Gtk.ButtonsType.NONE,
        text="Save changes to '" + _document_name + "' before closing?",
      )
      _dialog.format_secondary_text("If you don't save, your recent changes will be permanently lost.")
      _dialog.add_buttons(
        "Close without Saving", Gtk.ResponseType.NO,
        Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
        Gtk.STOCK_SAVE, Gtk.ResponseType.YES,
      )
      _dialog.set_default_response(Gtk.ResponseType.YES)
      _response = _dialog.run()
      _dialog.destroy()

      if _response == Gtk.ResponseType.YES:
        self._on_save(None)
        _result = not self._textbuffer.get_modified()
      else:
        _result = (_response == Gtk.ResponseType.NO)
    return _result


  def _on_delete_event(self, _widget, _event):
    #  Intercept window close events to confirm discarding unsaved buffer changes.
    _result = not self._confirm_discard_changes()
    return _result


  def _on_exit(self, _widget):
    #  Confirm unsaved changes and terminate the GTK main loop.
    if self._confirm_discard_changes():
      Gtk.main_quit()


  #
  #  Menu bar and toolbar construction.
  #

  def _create_menubar(self):
    #  Build the top-level File, Edit, Format, and Help menu bar.
    _menubar = Gtk.MenuBar()

    _file_menu = Gtk.Menu()  # File operations submenu.
    _file_item = Gtk.MenuItem(label="File")
    _file_item.set_submenu(_file_menu)
    _file_entries = [
      ("New...", self._on_new),
      ("Open...", self._on_open),
      ("Save", self._on_save),
      ("Save As...", self._on_save_as),
      ("Reload", self._on_reload),
      (None, None),
      ("Exit", self._on_exit),
    ]
    self._populate_menu(_file_menu, _file_entries)

    _edit_menu = Gtk.Menu()  # Clipboard and preferences submenu.
    _edit_item = Gtk.MenuItem(label="Edit")
    _edit_item.set_submenu(_edit_menu)
    _edit_entries = [
      ("Cut", self._on_cut),
      ("Copy", self._on_copy),
      ("Paste", self._on_paste),
      ("Delete", self._on_delete_selection),
      (None, None),
      ("Preferences", self._on_preferences_dialog),
    ]
    self._populate_menu(_edit_menu, _edit_entries)

    _format_menu = Gtk.Menu()  # Typography, alignment, and text colour submenu.
    _format_item = Gtk.MenuItem(label="Format")
    _format_item.set_submenu(_format_menu)
    _format_item.connect("select", self._on_format_menu_select)
    _format_entries = [
      ("Font...", self._on_format_font_dialog),
      ("Alignment...", self._on_format_alignment_dialog),
      ("Numbering...", self._on_format_numbering_dialog),
    ]
    self._populate_menu(_format_menu, _format_entries)
    self._menu_numbering = _format_menu.get_children()[-1]
    self._menu_numbering.set_sensitive(False)  # Greyed out unless cursor is on an ordered list item.

    _help_menu = Gtk.Menu()  # License and version metadata submenu.
    _help_item = Gtk.MenuItem(label="Help")
    _help_item.set_submenu(_help_menu)
    _help_entries = [
      ("Licence", self._on_help_license),
      ("About", self._on_help_about),
    ]
    self._populate_menu(_help_menu, _help_entries)

    _menubar.append(_file_item)
    _menubar.append(_edit_item)
    _menubar.append(_format_item)
    _menubar.append(_help_item)
    _result = _menubar
    return _result


  def _populate_menu(self, _menu, _entries):
    #  Populate a Gtk.Menu widget from a list of (label, callback) tuples.
    for _label, _callback in _entries:
      if _label is None:
        _menu.append(Gtk.SeparatorMenuItem())  # Insert horizontal divider line.
      else:
        _menu_item = Gtk.MenuItem(label=_label)
        _menu_item.connect("activate", _callback)
        _menu.append(_menu_item)


  def _create_toolbar(self):
    #  Construct the quick-action toolbar with file, clipboard, colour, and find controls.
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)

    _toolbar_items = [
      ("New", "document-new", self._on_new),
      ("Open", "document-open", self._on_open),
      ("Save", "document-save", self._on_save),
      (" ", None, None),
      ("Cut", "edit-cut", self._on_cut),
      ("Paste", "edit-paste", self._on_paste),
      ("Copy", "edit-copy", self._on_copy),
      (" ", None, None),
      ("Find", "edit-find", self._on_find_dialog),
    ]

    for _label, _icon_name, _callback in _toolbar_items:
      if _label is None:
        _toolbar.insert(Gtk.SeparatorToolItem(), -1)
      elif _label == " ":
        _spacer = Gtk.SeparatorToolItem()
        _spacer.set_draw(False)  # Insert invisible spacer between button groups.
        _toolbar.insert(_spacer, -1)
      else:
        _button = Gtk.ToolButton(label=_label)
        _button.set_icon_name(_icon_name)
        _button.set_tooltip_text(_label)
        _button.connect("clicked", _callback)
        _toolbar.insert(_button, -1)

    _result = _toolbar
    return _result


  def _create_format_toolbar(self):
    #  Construct the secondary formatting toolbar with Font, Size, Style, Colour, and Alignment controls.
    _toolbar = Gtk.Toolbar()
    _toolbar.set_style(Gtk.ToolbarStyle.ICONS)

    self._font_combo = Gtk.ComboBoxText()  # Font family selector dropdown.
    self._font_combo.set_tooltip_text("Font")
    _pango_context = self._textview.get_pango_context()
    self._font_families = sorted([
      _family.get_name() for _family in _pango_context.list_families()
      if not _family.get_name().startswith("MathJax_")
    ])
    for _name in self._font_families:
      self._font_combo.append_text(_name)

    _default_family, _default_points = self._get_default_font_info()
    if _default_family in self._font_families:
      self._font_combo.set_active(self._font_families.index(_default_family))
    self._font_combo.connect("changed", self._on_font_combo_changed)

    _font_tool_item = Gtk.ToolItem()
    _font_tool_item.add(self._font_combo)
    _toolbar.insert(_font_tool_item, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)  # Insert small gap between font family and font size dropdowns.
    _toolbar.insert(_spacer_font, -1)

    self._size_combo = Gtk.ComboBoxText.new_with_entry()  # Editable point-size dropdown.
    self._size_combo.set_tooltip_text("Font Size")
    _size_entry = self._size_combo.get_child()
    _size_entry.set_width_chars(4)  # Keep size box compact like classic WordPad.
    _size_entry.connect("activate", self._on_size_entry_activate)

    _standard_sizes = (8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72)
    for _size_val in _standard_sizes:
      self._size_combo.append_text(format(_size_val, "d"))
    _size_entry.set_text(format(int(round(_default_points)), "d"))
    self._size_combo.connect("changed", self._on_size_combo_changed)

    _size_tool_item = Gtk.ToolItem()
    _size_tool_item.add(self._size_combo)
    _toolbar.insert(_size_tool_item, -1)

    _spacer_font = Gtk.SeparatorToolItem()
    _spacer_font.set_draw(False)  # Insert small gap between font family and font size dropdowns.
    _toolbar.insert(_spacer_font, -1)

    _list_store = Gtk.ListStore(str, GdkPixbuf.Pixbuf, str)  # Columns: style_key, preview_pixbuf, tooltip.
    for _style_key, _style_label in self._list_choices:
      _icon_pixbuf = self._make_list_icon_pixbuf(_style_key)
      _list_store.append([_style_key, _icon_pixbuf, _style_label])

    self._list_combo = Gtk.ComboBox.new_with_model(_list_store)
    self._list_combo.set_tooltip_text("List Style")
    self._list_combo.set_size_request(46, -1)  # Lock combo width so toolbar never shifts on selection.
    _icon_renderer = Gtk.CellRendererPixbuf()
    _icon_renderer.set_fixed_size(22, 22)  # Keep pixbuf cell dimensions constant across all rows.
    self._list_combo.pack_start(_icon_renderer, False)
    self._list_combo.add_attribute(_icon_renderer, "pixbuf", 1)
    self._list_combo.set_active(0)  # Default selection to "none" (plain paragraph).
    self._list_combo.connect("changed", self._on_list_combo_changed)

    _list_tool_item = Gtk.ToolItem()
    _list_tool_item.set_size_request(48, -1)  # Lock ToolItem width so toolbar never shifts on hover.
    self._list_combo.set_halign(Gtk.Align.FILL)
    _list_tool_item.add(self._list_combo)
    _toolbar.insert(_list_tool_item, -1)


    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Divider before Bold, Italic, Underline, and Colour.

    self._btn_bold = Gtk.ToggleToolButton()
    self._btn_bold.set_icon_name("format-text-bold")
    self._btn_bold.set_tooltip_text("Bold")
    self._btn_bold.connect("toggled", self._on_toggle_bold)
    _toolbar.insert(self._btn_bold, -1)

    self._btn_italic = Gtk.ToggleToolButton()
    self._btn_italic.set_icon_name("format-text-italic")
    self._btn_italic.set_tooltip_text("Italic")
    self._btn_italic.connect("toggled", self._on_toggle_italic)
    _toolbar.insert(self._btn_italic, -1)

    self._btn_underline = Gtk.ToggleToolButton()
    self._btn_underline.set_icon_name("format-text-underline")
    self._btn_underline.set_tooltip_text("Underline")
    self._btn_underline.connect("toggled", self._on_toggle_underline)
    _toolbar.insert(self._btn_underline, -1)

    _btn_colour = Gtk.ToolButton()
    _btn_colour.set_icon_name("gtk-select-color")
    _btn_colour.set_tooltip_text("Colour")
    _btn_colour.connect("clicked", self._on_toolbar_color)
    _toolbar.insert(_btn_colour, -1)

    _toolbar.insert(Gtk.SeparatorToolItem(), -1)  # Divider before paragraph alignment toggle buttons.

    self._btn_align_left = Gtk.ToggleToolButton()
    self._btn_align_left.set_icon_name("format-justify-left")
    self._btn_align_left.set_tooltip_text("Align Left")
    self._btn_align_left.set_active(True)
    self._btn_align_left.connect("toggled", self._on_toggle_align, self._tag_left)
    _toolbar.insert(self._btn_align_left, -1)

    self._btn_align_center = Gtk.ToggleToolButton()
    self._btn_align_center.set_icon_name("format-justify-center")
    self._btn_align_center.set_tooltip_text("Centre")
    self._btn_align_center.connect("toggled", self._on_toggle_align, self._tag_center)
    _toolbar.insert(self._btn_align_center, -1)

    self._btn_align_right = Gtk.ToggleToolButton()
    self._btn_align_right.set_icon_name("format-justify-right")
    self._btn_align_right.set_tooltip_text("Align Right")
    self._btn_align_right.connect("toggled", self._on_toggle_align, self._tag_right)
    _toolbar.insert(self._btn_align_right, -1)

    _result = _toolbar
    return _result


  def _make_list_icon_pixbuf(self, _style_key):
    #  Render a square 22x22 Cairo icon previewing a list marker style alongside text lines.
    _width = 22
    _height = 22
    _surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, _width, _height)
    _ctx = cairo.Context(_surface)

    if sys.version_info[0] < 3:
      _bullet = unichr(0x2022)
    else:
      _bullet = chr(0x2022)

    _markers = {
      "none": ("", ""),
      "bullet": (_bullet, _bullet),
      "dec": ("1.", "2."),
      "lcltr": ("a.", "b."),
      "ucltr": ("A.", "B."),
      "lcrm": ("i.", "ii."),
      "ucrm": ("I.", "II."),
    }

    _top_glyph, _bot_glyph = _markers.get(_style_key, ("", ""))

    _ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    _ctx.set_font_size(7.0)
    _ctx.set_source_rgba(0.15, 0.15, 0.15, 1.0)

    if _top_glyph:
      _ctx.move_to(1.0, 8.0)
      _ctx.show_text(_top_glyph)
    if _bot_glyph:
      _ctx.move_to(1.0, 17.0)
      _ctx.show_text(_bot_glyph)

    if _style_key == "none":
      _line_x = 2.0
    else:
      _line_x = 11.0
    _line_end = 20.0
    _ctx.set_line_width(1.6)
    _ctx.set_source_rgba(0.25, 0.25, 0.25, 1.0)
    for _y_pos in (5.5, 14.5):
      _ctx.move_to(_line_x, _y_pos)
      _ctx.line_to(_line_end, _y_pos)
      _ctx.stroke()

    _result = Gdk.pixbuf_get_from_surface(_surface, 0, 0, _width, _height)
    return _result


  def _sync_format_toolbar(self):
    #  Update all format toolbar dropdowns and toggle buttons to reflect formatting at the cursor.
    self._syncing_toolbar = True
    try:
      _default_family, _default_points = self._get_default_font_info()
      _family = _default_family
      _points = _default_points

      _probe_iter = self._get_cursor_probe()
      for _tag in _probe_iter.get_tags():
        if _tag.get_property("family-set") and _tag.get_property("family"):
          _family = _tag.get_property("family")
        if _tag.get_property("size-set"):
          _points = _tag.get_property("size") / float(Pango.SCALE)

      if _family in self._font_families:
        self._font_combo.set_active(self._font_families.index(_family))
      else:
        self._font_combo.set_active(-1)

      _size_entry = self._size_combo.get_child()
      _size_entry.set_text(format(_points, "g"))

      self._btn_bold.set_active(_probe_iter.has_tag(self._tag_bold))
      self._btn_italic.set_active(_probe_iter.has_tag(self._tag_italic))
      self._btn_underline.set_active(_probe_iter.has_tag(self._tag_underline))

      self._btn_align_left.set_active(
        not _probe_iter.has_tag(self._tag_center) and not _probe_iter.has_tag(self._tag_right)
      )
      self._btn_align_center.set_active(_probe_iter.has_tag(self._tag_center))
      self._btn_align_right.set_active(_probe_iter.has_tag(self._tag_right))

      _line_iter = _probe_iter.copy()
      _line_iter.set_line_offset(0)
      _active_list_style = self._get_paragraph_list_style(_line_iter)
      _list_index = 0
      for _idx, (_style_key, _style_label) in enumerate(self._list_choices):
        if _style_key == _active_list_style:
          _list_index = _idx
      self._list_combo.set_active(_list_index)

    finally:
      self._syncing_toolbar = False


  def _apply_style_toggle(self, _tag, _is_active):
    #  Apply a character style tag to the selection, or queue it for empty-cursor typing.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _start_iter, _end_iter = _bounds
      if _is_active:
        self._textbuffer.apply_tag(_tag, _start_iter, _end_iter)
      else:
        self._textbuffer.remove_tag(_tag, _start_iter, _end_iter)
      self._raise_style_tags()  # Keep bold, italic, and underline priority above font tags.
    else:
      self._pending_style_tags[_tag] = _is_active  # Queue style override for next typed characters.


  def _get_paragraph_list_style(self, _line_iter):
    #  Return the active list style key ("bullet", "dec", etc.) on _line_iter, or "none".
    _active_style = "none"
    for _style_key, _list_tag in self._list_tags.items():
      if _line_iter.has_tag(_list_tag):
        _active_style = _style_key
    _result = _active_style
    return _result


  def _strip_list_prefix(self, _line_start_iter, _style_key):
    #  Remove the leading bullet or alphanumeric/Roman marker prefix from a list paragraph.
    if _style_key != "none":
      _line_end_iter = _line_start_iter.copy()
      if not _line_end_iter.ends_line():
        _line_end_iter.forward_to_line_end()
      _line_text = self._textbuffer.get_text(_line_start_iter, _line_end_iter, False)
      if sys.version_info[0] < 3 and isinstance(_line_text, str):
        _line_text = _line_text.decode("utf-8", errors="replace")
      _prefix_len = 0

      if sys.version_info[0] < 3:
        _bullet = unichr(0x2022)
      else:
        _bullet = chr(0x2022)

      if _style_key == "bullet":
        if _line_text.startswith(_bullet + " "):
          _prefix_len = 2
        elif _line_text.startswith(_bullet):
          _prefix_len = 1
      else:
        _dot_pos = _line_text.find(". ")
        if 0 < _dot_pos <= 12:
          _token = _line_text[:_dot_pos]
          if _token.isalnum():
            _prefix_len = _dot_pos + 2

      if _prefix_len > 0:
        _del_end = _line_start_iter.copy()
        _del_end.forward_chars(_prefix_len)
        self._textbuffer.delete(_line_start_iter, _del_end)


  def _on_list_combo_changed(self, _combo):
    #  Apply the chosen list style from the toolbar dropdown to all selected paragraphs.
    if not self._syncing_toolbar:
      _vertical_adjust = self._scrolled_window.get_vadjustment()
      _saved_scroll = _vertical_adjust.get_value()
      _viewport = self._scrolled_window.get_child()
      if isinstance(_viewport, Gtk.Viewport):
        _viewport.set_focus_vadjustment(Gtk.Adjustment())  # Detach viewport focus tracking from scrollbar.

      _active_idx = _combo.get_active()
      if 0 <= _active_idx < len(self._list_choices):
        _target_style = self._list_choices[_active_idx][0]
        self._apply_list_style(_target_style)
      self._textview.grab_focus()

      def _finish_list_scroll():
        _vertical_adjust.set_value(_saved_scroll)
        if isinstance(_viewport, Gtk.Viewport):
          _viewport.set_focus_vadjustment(_vertical_adjust)
        return False

      GLib.idle_add(_finish_list_scroll, priority=GLib.PRIORITY_LOW)


  def _apply_list_style(self, _target_style):
    #  Convert all paragraphs spanning the selection (or current line) to _target_style.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _start_iter, _end_iter = _bounds
      if _end_iter.starts_line() and _end_iter.compare(_start_iter) > 0:
        _end_iter.backward_char()  # Exclude trailing line if selection ends right at its start.
    else:
      _insert_mark = self._textbuffer.get_insert()
      _start_iter = self._textbuffer.get_iter_at_mark(_insert_mark)
      _end_iter = _start_iter.copy()

    _first_line = _start_iter.get_line()
    _last_line = _end_iter.get_line()
    _item_number = 1

    _vertical_adjust = self._scrolled_window.get_vadjustment()
    _saved_scroll = _vertical_adjust.get_value()

    self._inserting_text = True
    try:
      for _line_num in range(_first_line, _last_line + 1):
        _line_start = self._textbuffer.get_iter_at_line(_line_num)
        _old_style = self._get_paragraph_list_style(_line_start)
        self._strip_list_prefix(_line_start, _old_style)

        _line_start = self._textbuffer.get_iter_at_line(_line_num)
        _line_end = _line_start.copy()
        if not _line_end.ends_line():
          _line_end.forward_to_line_end()

        for _list_tag in self._list_tags.values():
          self._textbuffer.remove_tag(_list_tag, _line_start, _line_end)

        if _target_style != "none":
          _marker_text = self._format_list_marker(_target_style, _item_number)
          self._textbuffer.insert(_line_start, _marker_text)
          self._apply_marker_protection(_line_num, len(_marker_text))
          _item_number += 1


          _line_start = self._textbuffer.get_iter_at_line(_line_num)
          _line_end = _line_start.copy()
          if not _line_end.ends_line():
            _line_end.forward_to_line_end()
          self._textbuffer.apply_tag(self._list_tags[_target_style], _line_start, _line_end)

      self._renumber_list_block(_first_line)
      if _last_line + 1 < self._textbuffer.get_line_count():
        self._renumber_list_block(_last_line + 1)
    finally:
      self._inserting_text = False


  def _renumber_list_block(self, _anchor_line, _start_number=None):
    #  Walk contiguous paragraphs sharing the same ordered list style around _anchor_line and renumber them.
    _total_lines = self._textbuffer.get_line_count()
    if 0 <= _anchor_line < _total_lines:
      _anchor_iter = self._textbuffer.get_iter_at_line(_anchor_line)
      _block_style = self._get_paragraph_list_style(_anchor_iter)
      if _block_style not in ("none", "bullet"):
        if _start_number is not None:
          _seq_index = _start_number
        else:
          _seq_index = self._get_list_block_start_number(_anchor_line)

        _first_line = _anchor_line
        _searching_back = True
        while _first_line > 0 and _searching_back:
          _prev_iter = self._textbuffer.get_iter_at_line(_first_line - 1)
          if self._get_paragraph_list_style(_prev_iter) == _block_style:
            _first_line -= 1
          else:
            _searching_back = False

        _scan_line = _first_line
        _scanning_forward = True
        while _scan_line < _total_lines and _scanning_forward:
          _line_iter = self._textbuffer.get_iter_at_line(_scan_line)
          if self._get_paragraph_list_style(_line_iter) == _block_style:
            self._strip_list_prefix(_line_iter, _block_style)
            _line_iter = self._textbuffer.get_iter_at_line(_scan_line)
            _marker_text = self._format_list_marker(_block_style, _seq_index)
            self._textbuffer.insert(_line_iter, _marker_text)
            self._apply_marker_protection(_scan_line, len(_marker_text))

            _line_start = self._textbuffer.get_iter_at_line(_scan_line)
            _line_end = _line_start.copy()
            if not _line_end.ends_line():
              _line_end.forward_to_line_end()
            self._textbuffer.apply_tag(self._list_tags[_block_style], _line_start, _line_end)
            _seq_index += 1
            _scan_line += 1
          else:
            _scanning_forward = False


  def _on_toggle_bold(self, _button):
    #  Toggle bold weight on the selected text when the Bold toolbar button is clicked.
    if not self._syncing_toolbar:
      self._apply_style_toggle(self._tag_bold, _button.get_active())
      self._textview.grab_focus()


  def _on_toggle_italic(self, _button):
    #  Toggle italic slant on the selected text when the Italic toolbar button is clicked.
    if not self._syncing_toolbar:
      self._apply_style_toggle(self._tag_italic, _button.get_active())
      self._textview.grab_focus()


  def _on_toggle_underline(self, _button):
    #  Toggle single underline on the selected text when the Underline toolbar button is clicked.
    if not self._syncing_toolbar:
      self._apply_style_toggle(self._tag_underline, _button.get_active())
      self._textview.grab_focus()


  def _on_toggle_align(self, _button, _align_tag):
    #  Set paragraph justification and enforce radio-like mutual exclusion across alignment buttons.
    if not self._syncing_toolbar:
      if _button.get_active():
        self._apply_alignment(_align_tag)
        self._sync_format_toolbar()  # Update active state across Left, Centre, and Right buttons.
      else:
        self._sync_format_toolbar()  # Prevent unchecking the currently active alignment button.
      self._textview.grab_focus()


  def _on_font_combo_changed(self, _widget):
    #  Apply the newly selected font family from the toolbar dropdown to the active selection.
    if not self._syncing_toolbar:
      _family = self._font_combo.get_active_text()
      if _family:
        self._current_font_desc.set_family(_family)
        self._apply_font_family(_family)
      self._textview.grab_focus()


  def _on_size_combo_changed(self, _widget):
    #  Apply a point size picked from the dropdown list (ignoring intermediate typing).
    if not self._syncing_toolbar and self._size_combo.get_active() != -1:
      _size_text = self._size_combo.get_active_text()
      if _size_text and _size_text.isdigit():
        _points = float(int(_size_text))
        if _points > 0:
          self._current_font_desc.set_size(int(round(_points * Pango.SCALE)))
          self._apply_font_size(_points)
      self._textview.grab_focus()


  def _on_size_entry_activate(self, _entry):
    #  Apply a custom point size typed directly into the size entry box when Enter is pressed.
    if not self._syncing_toolbar:
      _raw_text = _entry.get_text().strip()
      if _raw_text.replace(".", "", 1).isdigit():
        _points = float(_raw_text)
        if 1.0 <= _points <= 500.0:
          self._current_font_desc.set_size(int(round(_points * Pango.SCALE)))
          self._apply_font_size(_points)
      self._textview.grab_focus()


  def _apply_font_family(self, _new_family):
    #  Apply _new_family across the selected range while preserving existing point sizes.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _start_iter, _end_iter = _bounds
      _default_family, _default_points = self._get_default_font_info()
      _run_start = _start_iter.copy()
      _scan_iter = _start_iter.copy()

      while _scan_iter.compare(_end_iter) < 0:
        _char_points = _default_points
        for _tag in _scan_iter.get_tags():
          if _tag.get_property("size-set"):
            _char_points = _tag.get_property("size") / float(Pango.SCALE)
        _next_iter = _scan_iter.copy()
        _next_iter.forward_char()

        _next_points = _default_points
        if _next_iter.compare(_end_iter) < 0:
          for _tag in _next_iter.get_tags():
            if _tag.get_property("size-set"):
              _next_points = _tag.get_property("size") / float(Pango.SCALE)

        if _next_iter.compare(_end_iter) >= 0 or abs(_next_points - _char_points) > 0.01:
          _rem_iter = _run_start.copy()
          while _rem_iter.compare(_next_iter) < 0:
            for _old_tag in _rem_iter.get_tags():
              if _old_tag.get_property("family-set") or _old_tag.get_property("size-set"):
                self._textbuffer.remove_tag(_old_tag, _run_start, _next_iter)
            _rem_iter.forward_char()
          _font_tag = self._make_font_tag(_new_family, _char_points)
          self._textbuffer.apply_tag(_font_tag, _run_start, _next_iter)
          _run_start = _next_iter.copy()
        _scan_iter = _next_iter

      self._raise_style_tags()  # Keep bold, italic, and underline priority above font tags.
    else:
      self._pending_font_family = _new_family  # Queue font family for next typed characters.


  def _apply_font_size(self, _new_points):
    #  Apply _new_points across the selected range while preserving existing font families.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _start_iter, _end_iter = _bounds
      _default_family, _default_points = self._get_default_font_info()
      _run_start = _start_iter.copy()
      _scan_iter = _start_iter.copy()

      while _scan_iter.compare(_end_iter) < 0:
        _char_family = _default_family
        for _tag in _scan_iter.get_tags():
          if _tag.get_property("family-set") and _tag.get_property("family"):
            _char_family = _tag.get_property("family")
        _next_iter = _scan_iter.copy()
        _next_iter.forward_char()

        _next_family = _default_family
        if _next_iter.compare(_end_iter) < 0:
          for _tag in _next_iter.get_tags():
            if _tag.get_property("family-set") and _tag.get_property("family"):
              _next_family = _tag.get_property("family")

        if _next_iter.compare(_end_iter) >= 0 or _next_family != _char_family:
          _rem_iter = _run_start.copy()
          while _rem_iter.compare(_next_iter) < 0:
            for _old_tag in _rem_iter.get_tags():
              if _old_tag.get_property("family-set") or _old_tag.get_property("size-set"):
                self._textbuffer.remove_tag(_old_tag, _run_start, _next_iter)
            _rem_iter.forward_char()
          _font_tag = self._make_font_tag(_char_family, _new_points)
          self._textbuffer.apply_tag(_font_tag, _run_start, _next_iter)
          _run_start = _next_iter.copy()
        _scan_iter = _next_iter

      self._raise_style_tags()  # Keep bold, italic, and underline priority above font tags.
    else:
      self._pending_font_points = _new_points  # Queue point size for next typed characters.



  def _on_buffer_mark_set(self, _buffer, _location, _mark):
    #  Synchronize the format toolbar dropdowns and buttons whenever the insertion cursor moves.
    if _mark == _buffer.get_insert() and not self._loading_file:
      if not self._inserting_text:
        self._pending_style_tags.clear()  # Discard pending style overrides on manual caret move.
        self._pending_font_family = None  # Discard pending font family on manual caret move.
        self._pending_font_points = None  # Discard pending font size on manual caret move.
        self._pending_rgba = None  # Discard pending text colour on manual caret move.
      self._sync_format_toolbar()


  def _on_format_menu_select(self, _widget):
    #  Save current selection marks and update Format submenu item sensitivity.
    self._save_selection_marks()
    _insert_mark = self._textbuffer.get_insert()
    _cursor_iter = self._textbuffer.get_iter_at_mark(_insert_mark)
    _line_start = self._textbuffer.get_iter_at_line(_cursor_iter.get_line())
    _active_style = self._get_paragraph_list_style(_line_start)
    self._menu_numbering.set_sensitive(_active_style not in ("none", "bullet"))


  def _on_toolbar_color(self, _widget):
    #  Preserve selection marks from the toolbar and launch the colour chooser dialog.
    self._save_selection_marks()
    self._on_format_color_dialog(_widget)


  def _on_find_dialog(self, _widget):
    #  Placeholder handler for the toolbar Find action.
    _result = None
    return _result


  def _on_cut(self, _widget):
    #  Cut selected text from the document buffer to the system clipboard.
    self._textbuffer.cut_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD), True)


  def _on_copy(self, _widget):
    #  Copy selected text from the document buffer to the system clipboard.
    self._textbuffer.copy_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD))


  def _on_paste(self, _widget):
    #  Paste text from the system clipboard into the document buffer.
    self._textbuffer.paste_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD), None, True)


  def _on_delete_selection(self, _widget):
    #  Delete the currently selected text range from the document buffer.
    self._textbuffer.delete_selection(True, True)


  #
  #  Formatting and informational dialogs.
  #

  def _on_preferences_dialog(self, _widget):
    #  Display the Preferences dialog showing default document font settings.
    _dialog = Gtk.Dialog(title="Preferences", transient_for=self, modal=True)
    _dialog.add_buttons(Gtk.STOCK_CLOSE, Gtk.ResponseType.CLOSE)
    _content_box = _dialog.get_content_area()
    _content_box.set_margin_top(15)
    _content_box.set_margin_bottom(15)
    _content_box.set_margin_start(15)
    _content_box.set_margin_end(15)
    _font_label = Gtk.Label(label="Default Font: " + DEFAULT_FONT)
    _content_box.add(_font_label)
    _dialog.show_all()
    _dialog.run()
    _dialog.destroy()


  def _on_format_font_dialog(self, _widget):
    #  Open a modal font chooser dialog and apply the chosen typeface and weight to the selection.
    self._dialog_open = True
    if not getattr(self, "_saved_sel_start", None):
      self._save_selection_marks()

    _probe_iter = self._get_cursor_probe()
    _font_desc = self._current_font_desc.copy()
    for _tag in _probe_iter.get_tags():
      if _tag.get_property("family-set") and _tag.get_property("family"):
        _font_desc.set_family(_tag.get_property("family"))
      if _tag.get_property("size-set"):
        _font_desc.set_size(_tag.get_property("size"))
    if _probe_iter.has_tag(self._tag_bold):
      _font_desc.set_weight(Pango.Weight.BOLD)
    if _probe_iter.has_tag(self._tag_italic):
      _font_desc.set_style(Pango.Style.ITALIC)

    _dialog = Gtk.FontChooserDialog(title="Select Font", transient_for=self, modal=True)
    _dialog.set_font_desc(_font_desc)
    _dialog.set_filter_func(self._filter_font_families)  # Exclude MathJax symbol font families.
    _response = _dialog.run()
    _new_desc = _dialog.get_font_desc().copy() if _response == Gtk.ResponseType.OK else None
    _dialog.destroy()
    self._dialog_open = False

    _bounds = self._restore_selection_marks()
    if _new_desc and _bounds:
      self._current_font_desc = _new_desc
      _start_iter, _end_iter = _bounds
      _scan_iter = _start_iter.copy()
      while _scan_iter.compare(_end_iter) < 0:
        for _old_tag in _scan_iter.get_tags():
          if _old_tag.get_property("family-set") or _old_tag.get_property("size-set"):
            self._textbuffer.remove_tag(_old_tag, _start_iter, _end_iter)
        _scan_iter.forward_char()

      _family = _new_desc.get_family() or "Sans"
      _points = (_new_desc.get_size() / float(Pango.SCALE)) if _new_desc.get_size() > 0 else 12.0
      _font_tag = self._make_font_tag(_family, _points)
      self._textbuffer.apply_tag(_font_tag, _start_iter, _end_iter)

      if _new_desc.get_weight() >= Pango.Weight.BOLD:
        self._textbuffer.apply_tag(self._tag_bold, _start_iter, _end_iter)
      else:
        self._textbuffer.remove_tag(self._tag_bold, _start_iter, _end_iter)

      if _new_desc.get_style() == Pango.Style.ITALIC:
        self._textbuffer.apply_tag(self._tag_italic, _start_iter, _end_iter)
      else:
        self._textbuffer.remove_tag(self._tag_italic, _start_iter, _end_iter)

      self._raise_style_tags()  # Keep bold, italic, and underline priority above font tags.
    self._textview.grab_focus()


  def _filter_font_families(self, _family, _face):
    #  Filter out MathJax internal font families from the font chooser dialog.
    _result = not _family.get_name().startswith("MathJax_")
    return _result


  def _on_format_alignment_dialog(self, _widget):
    #  Open a modal radio-button dialog to set paragraph justification.
    _dialog = Gtk.Dialog(title="Alignment", transient_for=self, modal=True)
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OK, Gtk.ResponseType.OK)
    _content_box = _dialog.get_content_area()
    _content_box.set_spacing(8)
    _content_box.set_margin_top(15)
    _content_box.set_margin_bottom(15)
    _content_box.set_margin_start(15)
    _content_box.set_margin_end(15)

    _radio_left = Gtk.RadioButton.new_with_label_from_widget(None, "Left")
    _radio_center = Gtk.RadioButton.new_with_label_from_widget(_radio_left, "Centre")
    _radio_right = Gtk.RadioButton.new_with_label_from_widget(_radio_left, "Right")
    _radio_justify = Gtk.RadioButton.new_with_label_from_widget(_radio_left, "Justify")

    _probe_iter = self._get_cursor_probe()
    if _probe_iter.has_tag(self._tag_center):
      _radio_center.set_active(True)
    elif _probe_iter.has_tag(self._tag_right):
      _radio_right.set_active(True)
    elif _probe_iter.has_tag(self._tag_justify):
      _radio_justify.set_active(True)
    else:
      _radio_left.set_active(True)

    for _radio_button in (_radio_left, _radio_center, _radio_right, _radio_justify):
      _content_box.pack_start(_radio_button, False, False, 0)

    _dialog.show_all()
    if _dialog.run() == Gtk.ResponseType.OK:
      if _radio_center.get_active():
        self._apply_alignment(self._tag_center)
      elif _radio_right.get_active():
        self._apply_alignment(self._tag_right)
      elif _radio_justify.get_active():
        self._apply_alignment(self._tag_justify)
      else:
        self._apply_alignment(self._tag_left)
    _dialog.destroy()
    self._textview.grab_focus()


  def _on_format_numbering_dialog(self, _widget):
    #  Open a dialog to set the starting number for the active ordered list block.
    self._save_selection_marks()
    self._dialog_open = True

    _insert_mark = self._textbuffer.get_insert()
    _cursor_iter = self._textbuffer.get_iter_at_mark(_insert_mark)
    _line_num = _cursor_iter.get_line()
    _line_start = self._textbuffer.get_iter_at_line(_line_num)
    _active_style = self._get_paragraph_list_style(_line_start)

    if _active_style not in ("none", "bullet"):
      _current_start = self._get_list_block_start_number(_line_num)
      _dialog = Gtk.Dialog(
        title="Numbering",
        transient_for=self,
        flags=Gtk.DialogFlags.MODAL | Gtk.DialogFlags.DESTROY_WITH_PARENT,
      )
      _dialog.add_button("Cancel", Gtk.ResponseType.CANCEL)
      _dialog.add_button("OK", Gtk.ResponseType.OK)
      _dialog.set_default_response(Gtk.ResponseType.OK)

      _content_area = _dialog.get_content_area()
      _content_area.set_border_width(12)
      _hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
      _label = Gtk.Label(label="Start at:")
      _hbox.pack_start(_label, False, False, 0)

      _adjustment = Gtk.Adjustment(
        value=_current_start, lower=1, upper=3999,
        step_increment=1, page_increment=10, page_size=0
      )
      _spin_button = Gtk.SpinButton(adjustment=_adjustment, climb_rate=1, digits=0)
      _spin_button.set_numeric(True)
      _spin_button.set_activates_default(True)  # Pressing Enter inside spin box confirms OK.
      _hbox.pack_start(_spin_button, True, True, 0)
      _content_area.pack_start(_hbox, False, False, 0)
      _dialog.show_all()

      _response = _dialog.run()
      _new_start = _spin_button.get_value_as_int()
      _dialog.destroy()

      if _response == Gtk.ResponseType.OK and 1 <= _new_start <= 3999:
        _vertical_adjust = self._scrolled_window.get_vadjustment()
        _saved_scroll = _vertical_adjust.get_value()
        self._inserting_text = True
        try:
          self._renumber_list_block(_line_num, _new_start)
        finally:
          self._inserting_text = False
        GLib.idle_add(_vertical_adjust.set_value, _saved_scroll)
        self._sync_format_toolbar()

    self._dialog_open = False
    self._restore_selection_marks()
    self._textview.grab_focus()


  def _on_format_color_dialog(self, _widget):
    #  Open a modal colour chooser dialog and apply the chosen foreground colour to the selection.
    self._dialog_open = True
    if not getattr(self, "_saved_sel_start", None):
      self._save_selection_marks()

    _probe_iter = self._get_cursor_probe()
    _rgba = self._current_rgba
    for _tag in _probe_iter.get_tags():
      if _tag.get_property("foreground-set"):
        _rgba = _tag.get_property("foreground-rgba")

    _dialog = Gtk.ColorChooserDialog(title="Select Text Colour", transient_for=self, modal=True)
    _dialog.set_rgba(_rgba)
    _response = _dialog.run()
    _new_rgba = _dialog.get_rgba() if _response == Gtk.ResponseType.OK else None
    _dialog.destroy()
    self._dialog_open = False

    _bounds = self._restore_selection_marks()
    if _new_rgba:
      self._current_rgba = _new_rgba
      if _bounds:
        _start_iter, _end_iter = _bounds
        _scan_iter = _start_iter.copy()
        while _scan_iter.compare(_end_iter) < 0:
          for _old_tag in _scan_iter.get_tags():
            if _old_tag.get_property("foreground-set"):
              self._textbuffer.remove_tag(_old_tag, _start_iter, _end_iter)
          _scan_iter.forward_char()
        _colour_tag = self._textbuffer.create_tag(None, foreground_rgba=_new_rgba)
        self._textbuffer.apply_tag(_colour_tag, _start_iter, _end_iter)
      else:
        self._pending_rgba = _new_rgba  # Queue text colour for next typed characters.
    self._textview.grab_focus()


  def _on_help_license(self, _widget):
    #  Display the GNU GPLv3+ license notice in a message dialog.
    _dialog = Gtk.MessageDialog(
      transient_for=self,
      modal=True,
      message_type=Gtk.MessageType.INFO,
      buttons=Gtk.ButtonsType.OK,
      text="GNU General Public License v3+",
    )
    _dialog.format_secondary_text(
      "This program is free software: you can redistribute it and/or modify "
      "it under the terms of the GNU General Public License as published by "
      "the Free Software Foundation, either version 3 of the License, or "
      "(at your option) any later version."
    )
    _dialog.run()
    _dialog.destroy()


  def _on_help_about(self, _widget):
    #  Display application version, description, and license metadata in an About dialog.
    _about_dialog = Gtk.AboutDialog(transient_for=self, modal=True)
    _about_dialog.set_program_name(NAME)
    _about_dialog.set_version(VERSION)
    _about_dialog.set_comments("Lightweight GTK 3 RTF word processor")
    _about_dialog.set_license_type(Gtk.License.GPL_3_0)
    _about_dialog.run()
    _about_dialog.destroy()


  #
  #  Document loading, saving, and RTF serialization.
  #

  def _reset_document(self):
    #  Unconditionally clear the text buffer, reset modified state, and restore the Untitled window title.
    self._textbuffer.set_text("")
    self._textbuffer.set_modified(False)
    self._current_file = None
    self.set_title("Untitled - " + NAME)

  def _on_new(self, _widget):
    #  Confirm unsaved changes and reset the editor to a blank document.
    if self._confirm_discard_changes():
      self._reset_document()


  def _load_file(self, _filepath):
    #  Read a file from disk and deserialize RTF markup or fall back to plain UTF-8 text.
    if not os.path.isfile(_filepath):
      _error("cannot open '" + _filepath + "': No such file")
    self._current_file = _filepath
    with open(self._current_file, "rb") as _file_handle:
      _raw_bytes = _file_handle.read()
    self._loading_file = True  # Suppress insert-text tag inheritance while populating buffer.
    try:
      self._textbuffer.set_text("")
      if _filepath.lower().endswith(".rtf") or _raw_bytes.lstrip().startswith(b"{\\rtf"):
        self._deserialize_rtf(_raw_bytes.decode("utf-8", errors="replace"))  # Parse Rich Text Format markup.
      else:
        self._textbuffer.set_text(_raw_bytes.decode("utf-8", errors="replace"))  # Fallback to plain UTF-8 text.
    finally:
      self._loading_file = False

    self._textbuffer.set_modified(False)
    self.set_title(os.path.basename(self._current_file) + " - " + NAME)


  def _on_open(self, _widget):
    #  Confirm unsaved changes, clear the current document, and prompt for a file to open.
    if self._confirm_discard_changes():
      self._reset_document()  # Clear the old document immediately so cancelling Open leaves a blank sheet.
      _dialog = Gtk.FileChooserDialog(
        title="Open Document", transient_for=self, action=Gtk.FileChooserAction.OPEN
      )
      _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OPEN, Gtk.ResponseType.OK)
      if _dialog.run() == Gtk.ResponseType.OK:
        self._load_file(_dialog.get_filename())
      _dialog.destroy()


  def _on_save(self, _widget):
    #  Save changes to the current RTF file, or prompt with Save As if untitled.
    if not self._current_file or not self._current_file.lower().endswith(".rtf"):
      self._on_save_as(_widget)
    else:
      self._write_rtf(self._current_file)


  def _on_save_as(self, _widget):
    #  Prompt for a destination filename and export the buffer as an RTF document.
    _dialog = Gtk.FileChooserDialog(
      title="Save Document As", transient_for=self, action=Gtk.FileChooserAction.SAVE
    )
    _dialog.set_do_overwrite_confirmation(True)
    _dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_SAVE, Gtk.ResponseType.OK)

    _filter_rtf = Gtk.FileFilter()
    _filter_rtf.set_name("Rich Text Format (*.rtf)")
    _filter_rtf.add_pattern("*.rtf")
    _dialog.add_filter(_filter_rtf)

    if self._current_file:
      _base_name, _extension = os.path.splitext(os.path.basename(self._current_file))
      _dialog.set_current_name(_base_name + ".rtf")
    else:
      _dialog.set_current_name("Untitled.rtf")

    if _dialog.run() == Gtk.ResponseType.OK:
      _chosen_path = _dialog.get_filename()
      if not _chosen_path.lower().endswith(".rtf"):
        _chosen_path = _chosen_path + ".rtf"  # Enforce .rtf file extension.
      self._current_file = _chosen_path
      self._write_rtf(self._current_file)
    _dialog.destroy()


  def _on_reload(self, _widget):
    #  Reload the active file from disk, discarding unsaved edits.
    if self._current_file and os.path.isfile(self._current_file):
      self._load_file(self._current_file)


  def _write_rtf(self, _filepath):
    #  Serialize the text buffer to RTF, write it as UTF-8 bytes, and clear modified state.
    _rtf_text = self._serialize_rtf()
    with open(_filepath, "wb") as _file_handle:
      _file_handle.write(_rtf_text.encode("utf-8"))
    self._textbuffer.set_modified(False)
    self.set_title(_filepath + " - " + NAME)


  def _serialize_rtf(self):
    #  Convert the Gtk.TextBuffer contents and formatting tags into an RTF 1.x string.
    _default_family, _default_points = self._get_default_font_info()
    if sys.version_info[0] < 3 and isinstance(_default_family, str):
      _default_family = _default_family.decode("utf-8", errors="replace")
    _default_half_points = int(round(_default_points * 2))  # RTF font sizes are expressed in half-points.
    _font_list = [_default_family]  # Font table list indexed by \fN.
    _colour_list = [None]  # Colour table list indexed by \cfN (index 0 represents default colour).
    _body_chunks = []
    _style_tag_set = set((
      self._tag_bold, self._tag_italic, self._tag_underline,
      self._tag_left, self._tag_center, self._tag_right, self._tag_justify,
    ))
    _style_tag_set.update(self._list_tags.values())  # Exclude hanging-indent list tags from font/colour checks.

    _pn_tokens = {
      "dec": "\\pndec",
      "lcltr": "\\pnlcltr",
      "ucltr": "\\pnucltr",
      "lcrm": "\\pnlcrm",
      "ucrm": "\\pnucrm",
    }

    _current_state = (0, _default_half_points, 0, False, False, False)  # Track active RTF formatting state.
    _cursor_iter = self._textbuffer.get_start_iter()
    _end_iter = self._textbuffer.get_end_iter()
    _at_paragraph_start = True  # Emit \pard only at the beginning of a true RTF paragraph.

    while not _cursor_iter.equal(_end_iter):
      if _at_paragraph_start:
        if _cursor_iter.has_tag(self._tag_center):
          _align_code = "\\qc"
        elif _cursor_iter.has_tag(self._tag_right):
          _align_code = "\\qr"
        elif _cursor_iter.has_tag(self._tag_justify):
          _align_code = "\\qj"
        else:
          _align_code = "\\ql"

        _list_style = self._get_paragraph_list_style(_cursor_iter)
        if _list_style != "none":
          if _list_style == "bullet":
            _pn_header = "{\\*\\pn\\pnlvlblt\\pnf1\\pnindent360{\\pntxtb\\'B7}}"
          else:
            _block_start = self._get_list_block_start_number(_cursor_iter.get_line())
            _pn_header = (
              "{\\*\\pn\\pnlvlbody\\pnf0\\pnindent360\\pnstart"
              + format(_block_start, "d")
              + _pn_tokens[_list_style]
              + "{\\pntxta.}}"
            )
          _body_chunks.append("\\pard" + _pn_header + "\\fi-360\\li720" + _align_code + " ")
          _line_end = _cursor_iter.copy()
          if not _line_end.ends_line():
            _line_end.forward_to_line_end()
          _line_text = self._textbuffer.get_text(_cursor_iter, _line_end, False)
          if sys.version_info[0] < 3 and isinstance(_line_text, str):
            _line_text = _line_text.decode("utf-8", errors="replace")

          _skip_chars = 0
          if _list_style == "bullet" and _line_text.startswith(u"\u2022 "):
            _skip_chars = 2
          else:
            _dot_pos = _line_text.find(". ")
            if 0 < _dot_pos <= 12 and _line_text[:_dot_pos].isalnum():
              _skip_chars = _dot_pos + 2

          if _skip_chars > 0:
            _marker_str = _line_text[:_skip_chars].strip()
            _escaped_marker = "\\'b7\\tab" if _list_style == "bullet" else _marker_str + "\\tab"
            _body_chunks.append("{\\pntext\\f0 " + _escaped_marker + "}")
            _cursor_iter.forward_chars(_skip_chars)  # Advance past visible prefix already stored in \pntext.
        else:
          _body_chunks.append("\\pard" + _align_code + " ")
        _at_paragraph_start = False

      if not _cursor_iter.equal(_end_iter):
        _char = _cursor_iter.get_char()
        if sys.version_info[0] < 3 and isinstance(_char, str):
          _char = _char.decode("utf-8", errors="replace")  # Decode multi-byte UTF-8 str to unicode scalar.
        if _char == "\n":
          _body_chunks.append("\\par\n")  # Convert newline into RTF paragraph break.
          _at_paragraph_start = True  # Next character begins a new RTF paragraph.
        elif _char != "\ufffc":
          _font_index = 0
          _font_half_points = _default_half_points
          _colour_index = 0

          for _tag in _cursor_iter.get_tags():
            if _tag not in _style_tag_set:
              if _tag.get_property("family-set"):
                _family = _tag.get_property("family")
                if _family:
                  if sys.version_info[0] < 3 and isinstance(_family, str):
                    _family = _family.decode("utf-8", errors="replace")
                  if _family not in _font_list:
                    _font_list.append(_family)  # Register new font family in document font table.
                  _font_index = _font_list.index(_family)
              if _tag.get_property("size-set"):
                _points = _tag.get_property("size") / float(Pango.SCALE)
                _font_half_points = int(round(_points * 2))
              if _tag.get_property("foreground-set"):
                _rgba = _tag.get_property("foreground-rgba")
                _rgb_triplet = (
                  int(round(_rgba.red * 255)),
                  int(round(_rgba.green * 255)),
                  int(round(_rgba.blue * 255)),
                )
                if _rgb_triplet not in _colour_list:
                  _colour_list.append(_rgb_triplet)  # Register new RGB colour triplet in colour table.
                _colour_index = _colour_list.index(_rgb_triplet)

          _is_bold = _cursor_iter.has_tag(self._tag_bold)
          _is_italic = _cursor_iter.has_tag(self._tag_italic)
          _is_underline = _cursor_iter.has_tag(self._tag_underline)
          _new_state = (_font_index, _font_half_points, _colour_index, _is_bold, _is_italic, _is_underline)

          if _new_state != _current_state:
            _control_words = []
            if _font_index != _current_state[0]:
              _control_words.append("\\f" + format(_font_index, "d"))
            if _font_half_points != _current_state[1]:
              _control_words.append("\\fs" + format(_font_half_points, "d"))
            if _colour_index != _current_state[2]:
              _control_words.append("\\cf" + format(_colour_index, "d"))
            if _is_bold != _current_state[3]:
              _control_words.append("\\b" if _is_bold else "\\b0")
            if _is_italic != _current_state[4]:
              _control_words.append("\\i" if _is_italic else "\\i0")
            if _is_underline != _current_state[5]:
              _control_words.append("\\ul" if _is_underline else "\\ulnone")
            _body_chunks.append("".join(_control_words) + " ")
            _current_state = _new_state

          if _char in ("\\", "{", "}"):
            _body_chunks.append("\\" + _char)  # Escape reserved RTF syntax characters.
          elif ord(_char) > 127:
            _body_chunks.append("\\u" + format(ord(_char), "d") + "?")  # Encode non-ASCII as RTF Unicode.
          else:
            _body_chunks.append(_char)

        _cursor_iter.forward_char()

    _font_table = ["{\\fonttbl"]  # Assemble RTF header font table block.
    for _index, _family in enumerate(_font_list):
      _font_table.append("{\\f" + format(_index, "d") + "\\fnil " + _family + ";}")
    _font_table.append("}\n")

    _colour_table = ["{\\colortbl;"]  # Assemble RTF header RGB colour table block.
    for _red, _green, _blue in _colour_list[1:]:
      _colour_table.append(
        "\\red" + format(_red, "d") + "\\green" + format(_green, "d") + "\\blue" + format(_blue, "d") + ";"
      )
    _colour_table.append("}\n")

    _result = "{\\rtf1\\ansi\\deff0\n" + "".join(_font_table) + "".join(_colour_table) + "".join(_body_chunks) + "}\n"
    return _result


  def _read_rtf_destination(self, _rtf_data, _offset):
    #  Read the destination control symbol or keyword immediately following an opening brace and backslash.
    _total_length = len(_rtf_data)
    _dest_name = ""
    _end_offset = _offset
    if _offset < _total_length:
      if _rtf_data[_offset] == "*":
        _dest_name = "*"  # Identify ignorable extension destination marker (\*).
        _end_offset = _offset + 1
      else:
        while _end_offset < _total_length and _rtf_data[_end_offset].isalpha():
          _end_offset += 1  # Scan ASCII letters of the destination control word.
        _dest_name = _rtf_data[_offset:_end_offset]
      if _end_offset < _total_length and _rtf_data[_end_offset] == " ":
        _end_offset += 1  # Consume optional trailing space delimiter after destination keyword.
    _result = (_dest_name, _end_offset)
    return _result


  def _parse_font_table(self, _rtf_data, _offset, _font_map):
    #  Consume an RTF \fonttbl group from _offset to its closing brace and populate _font_map.
    _total_length = len(_rtf_data)
    _depth = 1  # Start at depth 1 because caller already consumed the opening brace of \fonttbl.
    _entry_chunks = []  # Accumulate characters belonging to the active font family name.
    _current_font_num = None
    _in_entry_group = False  # Distinguish grouped {\f0 Arial;} entries from flat \f0 Arial; entries.

    while _offset < _total_length and _depth > 0:
      _char = _rtf_data[_offset]
      if _char == "\\":
        _offset += 1
        if _offset < _total_length and _rtf_data[_offset] == "f":
          _digit_end = _offset + 1
          while _digit_end < _total_length and _rtf_data[_digit_end].isdigit():
            _digit_end += 1
          if _digit_end > _offset + 1:
            _current_font_num = int(_rtf_data[_offset + 1:_digit_end])  # Capture \fN slot index.
            _offset = _digit_end
          else:
            _offset += 1
        else:
          while _offset < _total_length and (_rtf_data[_offset].isalnum() or _rtf_data[_offset] == "-"):
            _offset += 1  # Skip font metadata control words such as \fnil, \fswiss, or \fcharset0.
          if _offset < _total_length and _rtf_data[_offset] == " ":
            _offset += 1  # Consume delimiter space separating metadata control word from font name.
      elif _char == "{":
        _depth += 1
        if _depth == 2:
          _in_entry_group = True  # Enter nested per-font sub-group.
          _entry_chunks = []
          _current_font_num = None
        _offset += 1
      elif _char == "}":
        if _depth == 2 and _in_entry_group:
          _family_name = "".join(_entry_chunks).replace(";", "").strip()
          if _current_font_num is not None and _family_name:
            _font_map[_current_font_num] = _family_name  # Record grouped font entry on sub-group close.
          _in_entry_group = False
        _depth -= 1
        _offset += 1
      elif _char == ";":
        if _depth == 1 and _current_font_num is not None:
          _family_name = "".join(_entry_chunks).strip()
          if _family_name:
            _font_map[_current_font_num] = _family_name  # Record flat font entry terminated by semicolon.
          _entry_chunks = []
          _current_font_num = None
        _offset += 1
      elif _char not in ("\r", "\n"):
        if _current_font_num is not None:
          _entry_chunks.append(_char)  # Collect visible characters of the font family name.
        _offset += 1
      else:
        _offset += 1  # Ignore literal line breaks inside the font table.
    _result = _offset
    return _result


  def _parse_colour_table(self, _rtf_data, _offset, _colour_map):
    #  Consume an RTF \colortbl group from _offset to its closing brace and populate _colour_map.
    _total_length = len(_rtf_data)
    _depth = 1  # Start at depth 1 because caller already consumed the opening brace of \colortbl.
    _colour_index = 0  # Slot 0 is typically an empty leading semicolon representing auto/default colour.
    _red = 0
    _green = 0
    _blue = 0
    _has_rgb = False  # Track whether current semicolon-delimited slot defines explicit RGB channels.

    while _offset < _total_length and _depth > 0:
      _char = _rtf_data[_offset]
      if _char == "{":
        _depth += 1
        _offset += 1
      elif _char == "}":
        _depth -= 1
        _offset += 1
      elif _char == ";":
        if _has_rgb:
          _colour_map[_colour_index] = Gdk.RGBA(_red / 255.0, _green / 255.0, _blue / 255.0, 1.0)
        _colour_index += 1  # Advance to next \cfN colour table slot on every semicolon.
        _red = 0
        _green = 0
        _blue = 0
        _has_rgb = False
        _offset += 1
      elif _char == "\\":
        _offset += 1
        _word_end = _offset
        while _word_end < _total_length and _rtf_data[_word_end].isalpha():
          _word_end += 1
        _word = _rtf_data[_offset:_word_end]
        _num_end = _word_end
        while _num_end < _total_length and _rtf_data[_num_end].isdigit():
          _num_end += 1
        if _num_end > _word_end:
          _val = int(_rtf_data[_word_end:_num_end])  # Parse 0-255 channel intensity value.
          if _word == "red":
            _red = _val
            _has_rgb = True
          elif _word == "green":
            _green = _val
            _has_rgb = True
          elif _word == "blue":
            _blue = _val
            _has_rgb = True
        _offset = _num_end
      else:
        _offset += 1  # Skip whitespace or line breaks between colour entries.
    _result = _offset
    return _result


  def _set_parsed_list_style(self, _state, _new_style):
    #  Set the active list style in parser state without overwriting an explicit \pnstartN value.
    if _state["list_style"] != _new_style and _state["last_list_style"] != _new_style:
      if _state["pn_start"] is None:
        _state["list_index"] = 1
    _state["list_style"] = _new_style
    _state["last_list_style"] = _new_style


  def _apply_rtf_control_word(self, _control_word, _param_value, _state,
    _font_map, _colour_map, _default_family, _default_points, _font_cache,
    _colour_cache):
    #  Update parser formatting state or emit paragraph breaks for a single RTF control word.
    if _control_word == "b":
      _state["bold"] = (_param_value != 0)
    elif _control_word == "i":
      _state["italic"] = (_param_value != 0)
    elif _control_word == "ul":
      _state["underline"] = (_param_value != 0)
    elif _control_word == "ulnone":
      _state["underline"] = False
    elif _control_word == "f" and _param_value is not None:
      _state["font"] = _font_map.get(_param_value, _default_family)
    elif _control_word == "fs" and _param_value is not None:
      _state["size"] = _param_value / 2.0  # Convert RTF half-points to typographic points.
    elif _control_word == "cf" and _param_value is not None:
      _state["rgba"] = _colour_map.get(_param_value, None)
    elif _control_word == "qc":
      _state["align"] = self._tag_center
    elif _control_word == "qr":
      _state["align"] = self._tag_right
    elif _control_word == "qj":
      _state["align"] = self._tag_justify
    elif _control_word == "ql":
      _state["align"] = self._tag_left
    elif _control_word == "pard":
      _state["align"] = self._tag_left  # Reset paragraph properties to default left alignment.
      _state["list_style"] = "none"  # Clear active list style on paragraph reset.
      _state["last_list_style"] = "none"
    elif _control_word == "pnlvlblt":
      self._set_parsed_list_style(_state, "bullet")
    elif _control_word in ("pndec", "pnlvlbody") and _state["list_style"] == "none":
      self._set_parsed_list_style(_state, "dec")
    elif _control_word == "pnlcltr":
      self._set_parsed_list_style(_state, "lcltr")
    elif _control_word == "pnucltr":
      self._set_parsed_list_style(_state, "ucltr")
    elif _control_word == "pnlcrm":
      self._set_parsed_list_style(_state, "lcrm")
    elif _control_word == "pnucrm":
      self._set_parsed_list_style(_state, "ucrm")
    elif _control_word == "pnstart" and _param_value is not None and _param_value > 0:
      if _state["pn_start"] != _param_value:
        _state["pn_start"] = _param_value
        _state["list_index"] = _param_value  # Apply starting number once at the beginning of the list block.
    elif _control_word == "tab":
      self._insert_styled_text("\t", _state, _font_cache, _colour_cache)  # Insert literal tab character.
    elif _control_word == "plain":
      _state["bold"] = False
      _state["italic"] = False
      _state["underline"] = False
      _state["font"] = _font_map.get(0, _default_family)
      _state["size"] = _default_points
      _state["rgba"] = None
    elif _control_word == "par":
      _is_empty_paragraph = self._textbuffer.get_end_iter().starts_line()
      _paragraph_state = dict(_state)
      _paragraph_state["bold"] = False
      _paragraph_state["italic"] = False
      _paragraph_state["underline"] = False
      _paragraph_state["rgba"] = None
      self._insert_styled_text("\n", _paragraph_state, _font_cache, _colour_cache)
      if _is_empty_paragraph:
        _state["list_style"] = "none"  # Blank paragraph terminates an active list block.
        _state["last_list_style"] = "none"
        _state["pn_start"] = None


  def _insert_styled_text(self, _text, _state, _font_cache, _colour_cache):
    #  Insert a contiguous text run into the buffer and apply tags matching the active RTF state.
    if _text:
      if _state["list_style"] == "none" and _text != "\n":
        _state["pn_start"] = None

      _default_family, _default_points = self._get_default_font_info()
      _insert_end = self._textbuffer.get_end_iter()
      if _state["list_style"] != "none" and _insert_end.starts_line() and _text != "\n":
        _marker_prefix = self._format_list_marker(_state["list_style"], _state["list_index"])
        _state["list_index"] += 1
        _text = _marker_prefix + _text

      _start_offset = _insert_end.get_offset()
      self._textbuffer.insert(_insert_end, _text)
      _start_iter = self._textbuffer.get_iter_at_offset(_start_offset)
      _end_iter = self._textbuffer.get_end_iter()

      _font_family = _state["font"]
      _font_points = _state["size"]
      if _font_family != _default_family or abs(_font_points - _default_points) > 0.01:
        _font_key = (_font_family, _font_points)
        if _font_key not in _font_cache:
          _font_cache[_font_key] = self._make_font_tag(_font_family, _font_points)  # Cache font tags to avoid bloat.
        self._textbuffer.apply_tag(_font_cache[_font_key], _start_iter, _end_iter)

      if _state["bold"]:
        self._textbuffer.apply_tag(self._tag_bold, _start_iter, _end_iter)
      if _state["italic"]:
        self._textbuffer.apply_tag(self._tag_italic, _start_iter, _end_iter)
      if _state["underline"]:
        self._textbuffer.apply_tag(self._tag_underline, _start_iter, _end_iter)
      self._textbuffer.apply_tag(_state["align"], _start_iter, _end_iter)

      if _state["list_style"] != "none":
        self._textbuffer.apply_tag(self._list_tags[_state["list_style"]], _start_iter, _end_iter)
        if _start_iter.starts_line() and _text != "\n":
          _marker_len = len(self._format_list_marker(_state["list_style"], _state["list_index"] - 1))
          self._apply_marker_protection(_start_iter.get_line(), _marker_len)

      _rgba = _state["rgba"]
      if _rgba is not None:
        _colour_key = (_rgba.red, _rgba.green, _rgba.blue)
        if _colour_key not in _colour_cache:
          _colour_cache[_colour_key] = self._textbuffer.create_tag(None, foreground_rgba=_rgba)  # Cache colour tags.
        self._textbuffer.apply_tag(_colour_cache[_colour_key], _start_iter, _end_iter)


  def _deserialize_rtf(self, _rtf_data):
    #  Parse an RTF document string in a single pass and populate the text buffer.
    _default_family, _default_points = self._get_default_font_info()
    _font_map = {0: _default_family}  # Map RTF \fN indices to font family names.
    _colour_map = {0: None}  # Map RTF \cfN indices to Gdk.RGBA instances.
    _font_cache = {}  # Cache created font tags by (family, size) key.
    _colour_cache = {}  # Cache created colour tags by (red, green, blue) key.
    _skip_destinations = (
      "*", "stylesheet", "info", "generator", "pict", "shppict",
      "nonshppict", "object", "fldinst", "themedata",
      "colorschememapping", "datastore", "pntext", "pntxtb", "pntxta",
    )

    _state = {
      "bold": False,
      "italic": False,
      "underline": False,
      "font": _font_map.get(0, _default_family),
      "size": _default_points,
      "rgba": None,
      "align": self._tag_left,
      "list_style": "none",
      "last_list_style": "none",
      "list_index": 1,
      "pn_start": None,
    }

    _state_stack = []  # Stack for saving and restoring formatting state across { ... } groups.
    _pending_chars = []  # Buffer contiguous characters sharing identical formatting state.
    _pending_state = None
    _group_depth = 0  # Track current nested brace depth across the document.
    _skip_depth = None  # Hold brace depth of an active non-body destination group to ignore.
    _pn_depth = None  # Hold brace depth when parsing a {\*\pn ...} paragraph numbering group.
    _offset = 0
    _total_length = len(_rtf_data)

    while _offset < _total_length:
      _char = _rtf_data[_offset]
      if _char == "{":
        if _pending_chars and _skip_depth is None and _pn_depth is None:
          self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
          _pending_chars = []  # Flush buffered run before entering a new group scope.
        _group_depth += 1
        _state_stack.append(dict(_state))  # Save enclosing formatting state on group entry.
        _offset += 1

        if _skip_depth is None:
          _probe = _offset
          while _probe < _total_length and _rtf_data[_probe] in (" ", "\t", "\r", "\n"):
            _probe += 1  # Skip optional whitespace between opening brace and destination keyword.
          if _probe < _total_length and _rtf_data[_probe] == "\\":
            _dest_name, _dest_end = self._read_rtf_destination(_rtf_data, _probe + 1)
            if _dest_name == "fonttbl":
              _offset = self._parse_font_table(_rtf_data, _dest_end, _font_map)  # Consume entire font table.
              if _state_stack:
                _state = _state_stack.pop()  # Pop saved state since _parse_font_table consumed closing brace.
              _group_depth -= 1
            elif _dest_name == "colortbl":
              _offset = self._parse_colour_table(_rtf_data, _dest_end, _colour_map)  # Consume entire colour table.
              if _state_stack:
                _state = _state_stack.pop()  # Pop saved state since _parse_colour_table consumed closing brace.
              _group_depth -= 1
            elif _dest_name in _skip_destinations:
              if _dest_name == "pntext" and _state["list_style"] == "none" and _state["last_list_style"] != "none":
                _state["list_style"] = _state["last_list_style"]  # Continue list across \par when \pntext repeats.
              if _dest_name == "*" and _rtf_data[_dest_end:_dest_end + 3] == "\\pn":
                _pn_depth = _group_depth  # Parse \pn control words in the main loop instead of skipping.
                _offset = _dest_end
              else:
                _skip_depth = _group_depth  # Suppress output until matching closing brace exits this depth.
                _offset = _dest_end
      elif _char == "}":
        if _pending_chars and _skip_depth is None and _pn_depth is None:
          self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
          _pending_chars = []  # Flush buffered run before restoring outer group formatting.
        _saved_list_style = _state["list_style"]
        _saved_list_index = _state["list_index"]
        _saved_pn_start = _state["pn_start"]
        if _state_stack:
          _state = _state_stack.pop()  # Restore formatting state from enclosing group.
        if _pn_depth is not None:
          _state["list_style"] = _saved_list_style  # Preserve list style discovered inside {\*\pn ...}.
          _state["list_index"] = _saved_list_index
          _state["pn_start"] = _saved_pn_start
          if _group_depth <= _pn_depth:
            _pn_depth = None  # Exit paragraph numbering group.
        if _skip_depth is not None and _group_depth <= _skip_depth:
          _skip_depth = None  # Re-enable text output now that skipped destination group has closed.
        if _group_depth > 0:
          _group_depth -= 1
        _offset += 1
      elif _char in ("\r", "\n"):
        _offset += 1  # Ignore raw line breaks outside explicit \par control words.
      elif _char == "\\":
        _offset += 1
        if _offset < _total_length:
          _escape_char = _rtf_data[_offset]
          if _escape_char in ("\\", "{", "}"):
            if _skip_depth is None and _pn_depth is None:
              if _pending_chars and _pending_state != _state:
                self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
                _pending_chars = []
              _pending_state = dict(_state)
              _pending_chars.append(_escape_char)  # Queue escaped literal brace or backslash.
            _offset += 1
          elif _escape_char == "'" and _offset + 2 < _total_length:
            if _skip_depth is None and _pn_depth is None:
              _hex_digits = _rtf_data[_offset + 1:_offset + 3]
              _decoded_char = self._decode_rtf_hex(_hex_digits)  # Decode Windows-1252 / Latin-1 \'hh escape.
              if _decoded_char:
                if _pending_chars and _pending_state != _state:
                  self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
                  _pending_chars = []
                _pending_state = dict(_state)
                _pending_chars.append(_decoded_char)
            _offset += 3
          elif (
            _escape_char == "u"
            and _offset + 1 < _total_length
            and (_rtf_data[_offset + 1].isdigit() or _rtf_data[_offset + 1] == "-")
          ):
            _digit_end = _offset + 1
            if _rtf_data[_digit_end] == "-":
              _digit_end += 1  # Include negative sign for signed 16-bit Unicode values above 32767.
            while _digit_end < _total_length and _rtf_data[_digit_end].isdigit():
              _digit_end += 1
            if _skip_depth is None and _pn_depth is None:
              _unicode_code = int(_rtf_data[_offset + 1:_digit_end])
              if _unicode_code < 0:
                _unicode_code += 65536  # Wrap signed 16-bit RTF code point into unsigned Unicode range.
              if sys.version_info[0] < 3:
                _unicode_char = unichr(_unicode_code)
              else:
                _unicode_char = chr(_unicode_code)
              if _pending_chars and _pending_state != _state:
                self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
                _pending_chars = []
              _pending_state = dict(_state)
              _pending_chars.append(_unicode_char)
            if _digit_end + 2 < _total_length and _rtf_data[_digit_end:_digit_end + 2] == "\\'":
              _offset = _digit_end + 4  # Skip ANSI \'hh fallback pair following a \uN Unicode escape.
            elif _digit_end < _total_length and _rtf_data[_digit_end] == "?":
              _offset = _digit_end + 1
            else:
              _offset = _digit_end
          else:
            _word_end = _offset
            while _word_end < _total_length and _rtf_data[_word_end].isalpha():
              _word_end += 1  # Scan ASCII letters forming the RTF control word name.
            _control_word = _rtf_data[_offset:_word_end]
            _param_end = _word_end
            while _param_end < _total_length and (_rtf_data[_param_end].isdigit() or _rtf_data[_param_end] == "-"):
              _param_end += 1  # Scan optional signed integer parameter attached to the control word.
            if _param_end > _word_end:
              _param_value = int(_rtf_data[_word_end:_param_end])
            else:
              _param_value = None
            if _param_end < _total_length and _rtf_data[_param_end] == " ":
              _param_end += 1  # Consume single space delimiter terminating the control word.

            if _control_word == "bin" and _param_value is not None and _param_value > 0:
              _offset = min(_total_length, _param_end + _param_value)  # Jump over raw binary bytes safely.
            elif _skip_depth is None:
              if _pending_chars:
                self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
                _pending_chars = []  # Flush buffered run before applying new formatting state.
              self._apply_rtf_control_word(
                _control_word, _param_value, _state, _font_map, _colour_map,
                _default_family, _default_points, _font_cache, _colour_cache
              )
              _offset = _param_end
            else:
              _offset = _param_end  # Advance past control word while inside a skipped destination group.
      else:
        if _skip_depth is None and _pn_depth is None:
          if _pending_chars and _pending_state != _state:
            self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
            _pending_chars = []
          _pending_state = dict(_state)
          _pending_chars.append(_char)  # Accumulate plain character into current formatting run.
        _offset += 1

    if _pending_chars and _skip_depth is None and _pn_depth is None:
      self._insert_styled_text("".join(_pending_chars), _pending_state, _font_cache, _colour_cache)
    self._raise_style_tags()  # Elevate bold, italic, and underline tag priority once after loading.


  #
  #  Common helper methods shared across editor features.
  #

  def _apply_marker_protection(self, _line_num, _marker):
    #  Lock the leading list marker and single delimiter space on _line_num with editable=False.
    if isinstance(_marker, int):
      _marker_len = _marker
    else:
      if sys.version_info[0] < 3 and isinstance(_marker, str):
        _marker = _marker.decode("utf-8", errors="replace")
      _marker_len = len(_marker)
    if _marker_len > 0:
      _m_start = self._textbuffer.get_iter_at_line(_line_num)
      _m_end = _m_start.copy()
      _m_end.forward_chars(_marker_len)
      self._textbuffer.apply_tag(self._tag_list_marker, _m_start, _m_end)


  def _parse_list_marker_value(self, _token, _style_key):
    #  Convert an existing list marker token ("5", "e", "iv") back to its 1-based integer index.
    _result = 1
    if _style_key == "dec" and _token.isdigit():
      _result = max(1, int(_token))
    elif _style_key in ("lcltr", "ucltr") and _token.isalpha():
      _total = 0
      for _ch in _token.upper():
        _total = (_total * 26) + (ord(_ch) - ord("A") + 1)
      _result = max(1, _total)
    elif _style_key in ("lcrm", "ucrm") and _token.isalpha():
      _roman_vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
      _total = 0
      _prev_val = 0
      for _ch in reversed(_token.upper()):
        _val = _roman_vals.get(_ch, 0)
        if _val < _prev_val:
          _total -= _val
        else:
          _total += _val
          _prev_val = _val
      _result = max(1, _total)
    return _result

  def _get_list_block_start_number(self, _anchor_line):
    #  Return the 1-based starting number of the contiguous ordered list block containing _anchor_line.
    _start_num = 1
    _total_lines = self._textbuffer.get_line_count()
    if 0 <= _anchor_line < _total_lines:
      _anchor_iter = self._textbuffer.get_iter_at_line(_anchor_line)
      _block_style = self._get_paragraph_list_style(_anchor_iter)
      if _block_style not in ("none", "bullet"):
        _first_line = _anchor_line
        _searching_back = True
        while _first_line > 0 and _searching_back:
          _prev_iter = self._textbuffer.get_iter_at_line(_first_line - 1)
          if self._get_paragraph_list_style(_prev_iter) == _block_style:
            _first_line -= 1
          else:
            _searching_back = False

        _first_iter = self._textbuffer.get_iter_at_line(_first_line)
        _first_end = _first_iter.copy()
        if not _first_end.ends_line():
          _first_end.forward_to_line_end()
        _line_text = self._textbuffer.get_text(_first_iter, _first_end, False)
        if sys.version_info[0] < 3 and isinstance(_line_text, str):
          _line_text = _line_text.decode("utf-8", errors="replace")
        _dot_pos = _line_text.find(". ")
        if 0 < _dot_pos <= 12:
          _start_num = self._parse_list_marker_value(_line_text[:_dot_pos], _block_style)
    _result = _start_num
    return _result


  def _save_selection_marks(self):
    #  Preserve the current selection range across focus changes when opening menus or dialogs.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _start_iter, _end_iter = _bounds
      self._saved_sel_start = self._textbuffer.create_mark(None, _start_iter, True)  # Left-gravity start mark.
      self._saved_sel_end = self._textbuffer.create_mark(None, _end_iter, False)  # Right-gravity end mark.
      self._textbuffer.apply_tag(self._tag_highlight, _start_iter, _end_iter)  # Pin highlight while unfocused.
      self._tag_highlight.set_priority(self._textbuffer.get_tag_table().get_size() - 1)  # Draw on top of tags.
    else:
      self._saved_sel_start = None
      self._saved_sel_end = None


  def _restore_selection_marks(self):
    #  Re-select previously saved selection marks and clear temporary visual highlight tags.
    _start_all, _end_all = self._textbuffer.get_bounds()
    self._textbuffer.remove_tag(self._tag_highlight, _start_all, _end_all)  # Clear simulated highlight.

    _result = self._textbuffer.get_selection_bounds()
    if not _result and getattr(self, "_saved_sel_start", None) and getattr(self, "_saved_sel_end", None):
      _start_iter = self._textbuffer.get_iter_at_mark(self._saved_sel_start)
      _end_iter = self._textbuffer.get_iter_at_mark(self._saved_sel_end)
      self._textbuffer.select_range(_start_iter, _end_iter)  # Re-establish native buffer selection range.
      _result = (_start_iter, _end_iter)
    return _result


  def _get_cursor_probe(self):
    #  Return a text iterator positioned at the selection start or immediately before the cursor.
    _bounds = self._textbuffer.get_selection_bounds()
    if _bounds:
      _result = _bounds[0].copy()
    else:
      _result = self._textbuffer.get_iter_at_mark(self._textbuffer.get_insert())
      if not _result.starts_line():
        _result.backward_char()  # Sample character immediately preceding the cursor.
    return _result


  def _apply_alignment(self, _tag):
    #  Apply an alignment tag across the selected range or the entire current line.
    _bounds = self._textbuffer.get_selection_bounds()
    if not _bounds:
      _insert_iter = self._textbuffer.get_iter_at_mark(self._textbuffer.get_insert())
      _start_iter = _insert_iter.copy()
      _start_iter.set_line_offset(0)
      _end_iter = _insert_iter.copy()
      if not _end_iter.ends_line():
        _end_iter.forward_to_line_end()
    else:
      _start_iter, _end_iter = _bounds

    for _align_tag in (self._tag_left, self._tag_center, self._tag_right, self._tag_justify):
      self._textbuffer.remove_tag(_align_tag, _start_iter, _end_iter)  # Strip mutually exclusive alignment tags.
    self._textbuffer.apply_tag(_tag, _start_iter, _end_iter)


  def _make_font_tag(self, _family, _points):
    #  Create an anonymous Gtk.TextTag for a specific font family and point size.
    _font_desc = Pango.FontDescription()
    _font_desc.set_family(_family)
    _font_desc.set_size(int(round(_points * Pango.SCALE)))
    _result = self._textbuffer.create_tag(None, font_desc=_font_desc)
    _result.set_property("weight-set", False)  # Prevent font tag from overriding bold weight.
    _result.set_property("style-set", False)  # Prevent font tag from overriding italic style.
    return _result


  def _get_default_font_info(self):
    #  Retrieve the default font family name and point size from the text view context.
    _context_font = self._textview.get_pango_context().get_font_description()
    _family = _context_font.get_family() or "Sans"
    _points = (_context_font.get_size() / float(Pango.SCALE)) if _context_font.get_size() > 0 else 12.0
    _result = (_family, _points)
    return _result


  def _raise_style_tags(self):
    #  Elevate bold, italic, and underline tag priorities so they override font tag defaults.
    _top_priority = self._textbuffer.get_tag_table().get_size() - 1
    for _style_tag in (self._tag_bold, self._tag_italic, self._tag_underline):
      _style_tag.set_priority(_top_priority)


  def _find_group_end(self, _text, _start_offset):
    #  Find the index of the closing brace matching an opening brace at _start_offset.
    _brace_depth = 0
    _scan_index = _start_offset
    _total_length = len(_text)
    _result = _total_length - 1
    _match_found = False

    while _scan_index < _total_length and not _match_found:
      if _text[_scan_index] == "{":
        _brace_depth += 1  # Enter nested RTF group.
      elif _text[_scan_index] == "}":
        _brace_depth -= 1  # Exit RTF group.
        if _brace_depth == 0:
          _result = _scan_index  # Record matching closing brace index.
          _match_found = True
      _scan_index += 1
    return _result


  def _extract_rtf_num(self, _text, _prefix):
    #  Extract an integer value immediately following a given RTF control prefix (e.g., \red).
    _result = 0
    _prefix_pos = _text.find(_prefix)
    if _prefix_pos != -1:
      _digit_start = _prefix_pos + len(_prefix)
      _digit_end = _digit_start
      while _digit_end < len(_text) and _text[_digit_end].isdigit():
        _digit_end += 1  # Advance past all contiguous ASCII digits.
      if _digit_end > _digit_start:
        _result = int(_text[_digit_start:_digit_end])
    return _result


  def _decode_rtf_hex(self, _hex_digits):
    #  Decode a two-digit RTF \'hh hexadecimal escape using Windows-1252 with Latin-1 fallback.
    _result = None
    _valid_hex = len(_hex_digits) == 2 and all(
      _character in "0123456789abcdefABCDEF" for _character in _hex_digits
    )
    if _valid_hex:
      _byte_value = int(_hex_digits, 16)
      _raw_byte = chr(_byte_value) if sys.version_info[0] < 3 else bytes([_byte_value])
      try:
        _result = _raw_byte.decode("cp1252")  # Decode standard Windows-1252 RTF code page.
      except UnicodeDecodeError:
        _result = _raw_byte.decode("latin-1")  # Fallback for undefined Windows-1252 byte slots.
    return _result


  def _format_list_marker(self, _style_key, _index):
    #  Build the visible prefix string (e.g. "* ", "1. ", "a. ", "iv. ") for a 1-based item index.
    _marker = u"\u2022 "
    if _style_key == "dec":
      _marker = format(_index, "d") + ". "
    elif _style_key == "lcltr":
      _marker = self._int_to_alpha(_index, False) + ". "
    elif _style_key == "ucltr":
      _marker = self._int_to_alpha(_index, True) + ". "
    elif _style_key == "lcrm":
      _marker = self._int_to_roman(_index, False) + ". "
    elif _style_key == "ucrm":
      _marker = self._int_to_roman(_index, True) + ". "
    _result = _marker
    return _result


  def _int_to_alpha(self, _number, _uppercase):
    #  Convert a 1-based positive integer into spreadsheet-style letters (1->a, 27->aa).
    _letters = []
    _value = max(1, _number)
    _base_ord = ord("A") if _uppercase else ord("a")
    while _value > 0:
      _value -= 1
      _letters.append(chr(_base_ord + (_value % 26)))
      _value //= 26
    _letters.reverse()
    _result = "".join(_letters)
    return _result


  def _int_to_roman(self, _number, _uppercase):
    #  Convert a 1-based positive integer into standard Roman numerals (1->i, 4->iv, 9->ix).
    _numerals = (
      (1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
      (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
      (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"),
    )
    _chunks = []
    _remaining = max(1, min(3999, _number))
    for _step_val, _roman_glyph in _numerals:
      while _remaining >= _step_val:
        _chunks.append(_roman_glyph)
        _remaining -= _step_val
    _roman_text = "".join(_chunks)
    _result = _roman_text.upper() if _uppercase else _roman_text
    return _result




#
#  Main program entry point.
#

def _on_signal(_signal_number):
  #  Handle POSIX termination signals cleanly by exiting the GTK main loop.
  if _signal_number == signal.SIGINT:
    sys.stdout.write("\n")
    sys.stdout.flush()
  Gtk.main_quit()
  _result = GLib.SOURCE_REMOVE
  return _result


def _main():
  #  Parse command-line arguments inline, instantiate the editor window, and run the GTK main loop.
  _initial_file = None
  _arg_count = 1  # Skip argv program name.
  while _arg_count < len(sys.argv):
    _argument = sys.argv[_arg_count]
    if _argument in ("-h", "--help"):
      _about()
    elif _argument in ("-v", "--version"):
      _version()
    elif _argument.startswith("--"):
      _error("unrecognized option -- '" + _argument[2:] + "'")
    elif _argument.startswith("-") and len(_argument) > 1:
      _error("invalid option -- '" + _argument[1:] + "'")
    else:
      if _initial_file is not None:
        _error("extra operand '" + _argument + "'")
      _initial_file = _argument
    _arg_count += 1

  _editor_window = _rtf_editor(_initial_file)
  _editor_window.connect("destroy", Gtk.main_quit)  # Terminate GTK event loop when window closes.
  GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGINT, _on_signal, signal.SIGINT)
  GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGTERM, _on_signal, signal.SIGTERM)
  _editor_window.show_all()
  Gtk.main()


if __name__ == "__main__":
  _main()
