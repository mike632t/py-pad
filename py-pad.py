#!/usr/bin/env python
#
#  py-pad
#
#  A very simple document editor using GTK3.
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
#  with this program.  If not, see <http://www.gnu.org/licenses/>.
#
#  28 Nov 26   0.1   - Initial version - MT
#

import os, sys
import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, Pango

NAME = "py-pad"
VERSION = "0.2"
DEFAULT_WIDTH = 1050
DEFAULT_HEIGHT = 750
PAGE_WIDTH = 680
PAGE_HEIGHT = 900
PAGE_MARGIN = 50
SIDEBAR_WIDTH = 250
DEFAULT_FONT = "Sans 12"


#
#  Command-line interface helpers.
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
#  Main GTK 3 RTF editor window.
#

class _rtf_editor(Gtk.Window):

  #
  #  Window initialization and document canvas setup.
  #

  def __init__(self, _initial_file=None):
    #  Initialize the main editor window, document sheet, and sidebar layout.
    super(_rtf_editor, self).__init__(title="Untitled - " + NAME)
    self.set_default_size(DEFAULT_WIDTH, DEFAULT_HEIGHT)
    self._current_file = None  # Track active file path on disk (None if unsaved).

    _main_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)  # Primary vertical layout container.
    self.add(_main_vbox)

    _menubar = self._create_menubar()  # Build classic GTK 3 menu bar.
    _main_vbox.pack_start(_menubar, False, False, 0)

    _workspace_hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)  # Split canvas and sidebar.
    _main_vbox.pack_start(_workspace_hbox, True, True, 0)

    _scrolled_window = Gtk.ScrolledWindow()  # Provide scrollbars when sheet exceeds viewport.
    _scrolled_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
    _workspace_hbox.pack_start(_scrolled_window, True, True, 0)

    self._apply_css()  # Register screen-level CSS before instantiating themed widgets.
    _canvas_background = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
    _canvas_background.get_style_context().add_class("desk-backdrop")  # Grey desk backdrop surrounding the page.
    _scrolled_window.add(_canvas_background)

    self._textview = Gtk.TextView()  # Primary editable document sheet widget.
    self._textview.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)  # Wrap at word boundaries, breaking long words if needed.
    self._textview.set_left_margin(PAGE_MARGIN)
    self._textview.set_right_margin(PAGE_MARGIN)
    self._textview.set_top_margin(PAGE_MARGIN)
    self._textview.set_bottom_margin(PAGE_MARGIN)
    self._textview.set_size_request(PAGE_WIDTH, PAGE_HEIGHT)
    self._textbuffer = self._textview.get_buffer()
    self._textview.connect("focus-in-event", self._on_textview_focus_in)

    _page_align = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)  # Center the fixed-width sheet horizontally.
    _page_align.pack_start(Gtk.Box(), True, True, 0)  # Flexible left spacer.
    _page_align.pack_start(self._textview, False, False, 20)
    _page_align.pack_start(Gtk.Box(), True, True, 0)  # Flexible right spacer.
    _canvas_background.pack_start(_page_align, True, True, 20)

    self._setup_text_tags()  # Create reusable Pango/GTK formatting tags.

    self._sidebar = self._create_sidebar()  # Build sidebar.
    self._updating_sidebar = False  # Guard flag to prevent recursive widget signal loops.
    self._textbuffer.connect("mark-set", self._on_cursor_moved)
    self._textbuffer.connect_after("insert-text", self._on_insert_text)
    _workspace_hbox.pack_start(self._sidebar, False, False, 0)

    if _initial_file:
      self._load_file(_initial_file)  # Load document specified on the command line.


  def _apply_css(self):
    #  Inject screen-wide CSS to style the desk backdrop, default sheet font, and selection colours.
    _font_desc = Pango.FontDescription.from_string(DEFAULT_FONT)
    _family = _font_desc.get_family() or "Sans"
    _points = (_font_desc.get_size() / float(Pango.SCALE)) if _font_desc.get_size() > 0 else 12.0
    _css_bytes = (
      ".desk-backdrop {\n"
      "  background-color: #e0e0e0;\n"
      "}\n"
      "textview {\n"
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

    # Query current GTK theme selection colours so simulated highlights match native selections.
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


  def _on_textview_focus_in(self, _widget, _event):
    #  Remove temporary selection highlight tag when the editor regains keyboard focus.
    if not getattr(self, "_dialog_open", False):
      _start_all, _end_all = self._textbuffer.get_bounds()
      self._textbuffer.remove_tag(self._tag_highlight, _start_all, _end_all)  # Restore native GTK selection.
    return False


  def _on_insert_text(self, _buffer, _location, _text, _byte_length):
    #  Inherit active character formatting onto newly typed text.
    _char_length = len(_text)
    if not self._updating_sidebar and not getattr(self, "_loading_file", False) and _char_length > 0:
      _end_iter = _location.copy()  # Iterator positioned immediately after inserted text.
      _start_iter = _location.copy()
      _start_iter.backward_chars(_char_length)  # Rewind iterator to start of newly inserted span.

      _probe_iter = _start_iter.copy()
      if _probe_iter.get_offset() > 0:
        _probe_iter.backward_char()  # Sample character immediately preceding the insertion point.
        for _tag in _probe_iter.get_tags():
          _buffer.apply_tag(_tag, _start_iter, _end_iter)  # Propagate preceding character tags forward.
      else:
        # Apply active sidebar button states when typing at offset 0 of an empty buffer.
        if self._button_bold.get_active():
          _buffer.apply_tag(self._tag_bold, _start_iter, _end_iter)
        if self._button_italic.get_active():
          _buffer.apply_tag(self._tag_italic, _start_iter, _end_iter)
        if self._button_underline.get_active():
          _buffer.apply_tag(self._tag_underline, _start_iter, _end_iter)
        _align_applied = False
        for _tag, _button in self._align_buttons.items():
          if not _align_applied and _button.get_active():
            _buffer.apply_tag(_tag, _start_iter, _end_iter)
            _align_applied = True


  #
  #  Menu bar construction and dialog handlers.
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
      ("Exit", Gtk.main_quit),
    ]
    self._populate_menu(_file_menu, _file_entries)

    _edit_menu = Gtk.Menu()  # Clipboard and preferences submenu.
    _edit_item = Gtk.MenuItem(label="Edit")
    _edit_item.set_submenu(_edit_menu)
    _edit_entries = [
      ("Cut", lambda _widget: self._textbuffer.cut_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD), True)),
      ("Copy", lambda _widget: self._textbuffer.copy_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD))),
      ("Paste", lambda _widget: self._textbuffer.paste_clipboard(Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD), None, True)),
      ("Delete", self._on_delete_selection),
      (None, None),
      ("Preferences", self._on_preferences_dialog),
    ]
    self._populate_menu(_edit_menu, _edit_entries)

    _format_menu = Gtk.Menu()  # Typography and paragraph alignment submenu.
    _format_item = Gtk.MenuItem(label="Format")
    _format_item.set_submenu(_format_menu)
    _format_item.connect("select", lambda _widget: self._save_selection_marks())  # Save selection before focus loss.
    _format_entries = [
      ("Font...", self._on_format_font_dialog),
      ("Paragraph...", self._on_format_paragraph_dialog),
      ("Colour", self._on_format_colour_dialog),
    ]
    self._populate_menu(_format_menu, _format_entries)

    _help_menu = Gtk.Menu()  # License and version info submenu.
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
    return _menubar


  def _populate_menu(self, _menu, _entries):
    #  Populate a Gtk.Menu widget from a list of (label, callback) tuples.
    for _label, _callback in _entries:
      if _label is None:
        _menu.append(Gtk.SeparatorMenuItem())  # Insert horizontal divider line.
      else:
        _menu_item = Gtk.MenuItem(label=_label)
        _menu_item.connect("activate", _callback)
        _menu.append(_menu_item)


  def _on_delete_selection(self, _widget):
    #  Delete the currently selected text range from the document buffer.
    self._textbuffer.delete_selection(True, True)


  def _on_reload(self, _widget):
    #  Reload the active file from disk, discarding unsaved edits.
    if self._current_file and os.path.isfile(self._current_file):
      self._load_file(self._current_file)


  def _on_preferences_dialog(self, _widget):
    #  Display the Preferences dialog to toggle sidebar visibility.
    _dialog = Gtk.Dialog(title="Preferences", parent=self, flags=0)
    _dialog.add_buttons(Gtk.STOCK_CLOSE, Gtk.ResponseType.CLOSE)
    _content_box = _dialog.get_content_area()
    _content_box.set_margin_top(15)
    _content_box.set_margin_bottom(15)
    _content_box.set_margin_start(15)
    _content_box.set_margin_end(15)
    _check_sidebar = Gtk.CheckButton(label="Show sidebar")
    _check_sidebar.set_active(self._sidebar.get_visible())  # Sync checkbox with current sidebar state.
    _check_sidebar.connect("toggled", lambda _widget: self._sidebar.set_visible(_widget.get_active()))
    _content_box.add(_check_sidebar)
    _dialog.show_all()
    _dialog.run()
    _dialog.destroy()


  def _on_help_license(self, _widget):
    #  Display the GNU GPLv3+ license notice in a message dialog.
    _dialog = Gtk.MessageDialog(
      parent=self,
      flags=0,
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


  def _on_format_font_dialog(self, _widget):
    #  Open a modal font chooser dialog and apply the chosen typeface to the selection.
    self._dialog_open = True  # Prevent focus-in handler from clearing simulated selection highlight.
    if not getattr(self, "_saved_sel_start", None):
      self._save_selection_marks()

    _dialog = Gtk.FontChooserDialog(title="Select Font", transient_for=self, modal=True)
    _current_desc = getattr(self, "_current_font_desc", Pango.FontDescription.from_string(DEFAULT_FONT))
    _dialog.set_font_desc(_current_desc)

    _response = _dialog.run()
    _new_desc = _dialog.get_font_desc().copy() if _response == Gtk.ResponseType.OK else None
    _dialog.destroy()
    self._dialog_open = False

    if _new_desc:
      self._current_font_desc = _new_desc
      self._apply_font_desc(_new_desc)
    else:
      self._restore_selection_marks()  # Restore selection if user cancelled the dialog.
    self._textview.grab_focus()
    self._sync_sidebar_to_cursor()


  def _on_font_changed(self, _font_button):
    #  Handle font selection updates triggered from the sidebar font button.
    if not self._updating_sidebar:
      self._apply_font_string(_font_button.get_font())
      self._textview.grab_focus()
      self._sync_sidebar_to_cursor()


  def _on_format_paragraph_dialog(self, _widget):
    #  Open a modal radio-button dialog to set paragraph justification.
    _dialog = Gtk.Dialog(title="Paragraph Alignment", parent=self, flags=0)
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

    # Pre-select the radio button matching current paragraph alignment.
    if self._align_buttons[self._tag_center].get_active():
      _radio_center.set_active(True)
    elif self._align_buttons[self._tag_right].get_active():
      _radio_right.set_active(True)
    elif self._align_buttons[self._tag_justify].get_active():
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
      self._sync_sidebar_to_cursor()
    _dialog.destroy()


  def _on_format_colour_dialog(self, _widget):
    #  Open a modal colour chooser dialog and apply the chosen text colour.
    self._dialog_open = True
    if not getattr(self, "_saved_sel_start", None):
      self._save_selection_marks()

    _dialog = Gtk.ColorChooserDialog(title="Select Text Colour", transient_for=self, modal=True)
    _current_rgba = getattr(self, "_current_rgba", Gdk.RGBA(0.0, 0.0, 0.0, 1.0))
    _dialog.set_rgba(_current_rgba)

    _response = _dialog.run()
    _new_rgba = _dialog.get_rgba() if _response == Gtk.ResponseType.OK else None
    _dialog.destroy()
    self._dialog_open = False

    if _new_rgba:
      self._current_rgba = _new_rgba
      self._apply_colour_rgba(_new_rgba)
    else:
      self._restore_selection_marks()  # Restore selection if user cancelled the dialog.
    self._textview.grab_focus()
    self._sync_sidebar_to_cursor()


  def _on_colour_changed(self, _colour_button):
    #  Handle colour selection updates triggered from the sidebar colour button.
    if not self._updating_sidebar:
      self._apply_colour_rgba(_colour_button.get_rgba())
      self._textview.grab_focus()
      self._sync_sidebar_to_cursor()

  #
  #  Create sidebar.
  #

  def _create_sidebar(self):
    #  Construct the right-hand sidebar with font, style, colour, and alignment controls.
    _sidebar_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    _sidebar_vbox.set_size_request(SIDEBAR_WIDTH, -1)
    _sidebar_vbox.set_margin_top(15)
    _sidebar_vbox.set_margin_bottom(15)
    _sidebar_vbox.set_margin_start(15)
    _sidebar_vbox.set_margin_end(15)

    _title_label = Gtk.Label()
    _title_label.set_markup("<b>Format</b>")
    _title_label.set_halign(Gtk.Align.START)
    _sidebar_vbox.pack_start(_title_label, False, False, 0)
    _sidebar_vbox.pack_start(Gtk.Separator(), False, False, 0)

    _font_label = Gtk.Label(label="Font & Size")
    _font_label.set_halign(Gtk.Align.START)
    _sidebar_vbox.pack_start(_font_label, False, False, 0)

    self._font_button = Gtk.FontButton()  # Font family and point-size selector button.
    self._font_button.set_can_focus(False)  # Prevent button click from stealing text selection focus.
    self._font_button.set_font(DEFAULT_FONT)
    self._font_button.connect("clicked", lambda _widget: self._save_selection_marks())
    self._font_button.connect("font-set", self._on_font_changed)
    _sidebar_vbox.pack_start(self._font_button, False, False, 0)

    _style_label = Gtk.Label(label="Style")
    _style_label.set_halign(Gtk.Align.START)
    _sidebar_vbox.pack_start(_style_label, False, False, 0)

    _style_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)  # Bold, Italic, Underline row.
    self._button_bold = Gtk.ToggleButton(label="B")
    self._button_italic = Gtk.ToggleButton(label="I")
    self._button_underline = Gtk.ToggleButton(label="U")

    _style_definitions = [
      (self._button_bold, self._tag_bold),
      (self._button_italic, self._tag_italic),
      (self._button_underline, self._tag_underline),
    ]
    for _button, _tag in _style_definitions:
      _button.connect("toggled", self._on_style_toggled, _tag)
      _style_box.pack_start(_button, True, True, 0)
    _sidebar_vbox.pack_start(_style_box, False, False, 0)

    _colour_label = Gtk.Label(label="Text Colour")
    _colour_label.set_halign(Gtk.Align.START)
    _sidebar_vbox.pack_start(_colour_label, False, False, 0)

    self._colour_button = Gtk.ColorButton()  # Foreground text colour picker button.
    self._colour_button.set_can_focus(False)
    self._colour_button.connect("clicked", lambda _widget: self._save_selection_marks())
    self._colour_button.connect("color-set", self._on_colour_changed)
    _sidebar_vbox.pack_start(self._colour_button, False, False, 0)

    _align_label = Gtk.Label(label="Alignment")
    _align_label.set_halign(Gtk.Align.START)
    _sidebar_vbox.pack_start(_align_label, False, False, 0)

    _align_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)  # Paragraph justification buttons.
    self._align_buttons = {
      self._tag_left: Gtk.ToggleButton(label="Left"),
      self._tag_center: Gtk.ToggleButton(label="Center"),
      self._tag_right: Gtk.ToggleButton(label="Right"),
      self._tag_justify: Gtk.ToggleButton(label="Justify"),
    }
    for _tag, _button in self._align_buttons.items():
      _button.connect("toggled", self._on_align_toggled, _tag)
      _align_box.pack_start(_button, True, True, 0)
    _sidebar_vbox.pack_start(_align_box, False, False, 0)

    return _sidebar_vbox


  def _on_style_toggled(self, _button, _tag):
    #  Apply or remove bold, italic, or underline tags when an sidebar style button is toggled.
    if not self._updating_sidebar:
      _bounds = self._textbuffer.get_selection_bounds()
      if _bounds:
        _start_iter, _end_iter = _bounds
        if _button.get_active():
          self._textbuffer.apply_tag(_tag, _start_iter, _end_iter)
        else:
          self._textbuffer.remove_tag(_tag, _start_iter, _end_iter)


  def _on_align_toggled(self, _button, _tag):
    #  Apply paragraph alignment when one of the sidebar alignment buttons is activated.
    if not self._updating_sidebar and _button.get_active():
      self._apply_alignment(_tag)
      self._sync_sidebar_to_cursor()


  def _on_cursor_moved(self, _buffer, _location, _mark):
    #  Trigger sidebar synchronization whenever the insertion cursor moves.
    if _mark == _buffer.get_insert():
      self._sync_sidebar_to_cursor()


  def _sync_sidebar_to_cursor(self):
    #  Read text tags at the cursor position and update sidebar controls to match.
    self._updating_sidebar = True  # Block signal handlers while updating widget states programmatically.
    _cursor_iter = self._textbuffer.get_iter_at_mark(self._textbuffer.get_insert())
    _probe_iter = _cursor_iter.copy()
    if not _probe_iter.starts_line():
      _probe_iter.backward_char()  # Sample formatting of the character immediately preceding the cursor.

    self._button_bold.set_active(_probe_iter.has_tag(self._tag_bold))
    self._button_italic.set_active(_probe_iter.has_tag(self._tag_italic))
    self._button_underline.set_active(_probe_iter.has_tag(self._tag_underline))

    _active_align = self._tag_left  # Default to left alignment when no explicit alignment tag is applied.
    _align_found = False
    for _tag in (self._tag_center, self._tag_right, self._tag_justify):
      if not _align_found and _probe_iter.has_tag(_tag):
        _active_align = _tag
        _align_found = True
    for _tag, _button in self._align_buttons.items():
      _button.set_active(_tag == _active_align)  # Enforce radio-button exclusivity across alignment toggles.

    _context_font = self._textview.get_pango_context().get_font_description()
    _family = _context_font.get_family() or "Sans"
    _points = (_context_font.get_size() / float(Pango.SCALE)) if _context_font.get_size() > 0 else 12.0
    _rgba = Gdk.RGBA(0.0, 0.0, 0.0, 1.0)

    # Override defaults with any character-specific font, size, or colour tags at cursor.
    for _tag in _probe_iter.get_tags():
      if _tag.get_property("family-set") and _tag.get_property("family"):
        _family = _tag.get_property("family")
      if _tag.get_property("size-set"):
        _points = _tag.get_property("size") / float(Pango.SCALE)
      if _tag.get_property("foreground-set"):
        _rgba = _tag.get_property("foreground-rgba")

    self._font_button.set_font(_family + " " + format(_points, "g"))
    self._colour_button.set_rgba(_rgba)
    self._updating_sidebar = False


  #
  #  Document loading, saving, and RTF serialization.
  #

  def _on_new(self, _widget):
    #  Reset the buffer and window title for a new blank document.
    self._textbuffer.set_text("")
    self._current_file = None
    self.set_title("Untitled - " + NAME)


  def _load_file(self, _filepath):
    #  Read a file from disk and deserialize RTF, GTK buffer format, or plain UTF-8 text.
    if not os.path.isfile(_filepath):
      _error("cannot open '" + _filepath + "': No such file")
    self._current_file = _filepath
    with open(self._current_file, "rb") as _file_handle:
      _raw_bytes = _file_handle.read()

    self._loading_file = True  # Suppress insert-text tag inheritance while populating buffer.
    try:
      self._textbuffer.set_text("")
      if _filepath.lower().endswith(".rtf"):
        self._deserialize_rtf(_raw_bytes.decode("utf-8", errors="replace"))  # Parse Rich Text Format markup.
      elif _raw_bytes.startswith(b"GTKTEXTBUFFERCONTENTS-0001"):
        _tagset_format = self._textbuffer.register_deserialize_tagset(None)  # Load serialized GtkTextBuffer.
        self._textbuffer.deserialize_set_can_create_tags(_tagset_format, True)
        self._textbuffer.deserialize(
          self._textbuffer, _tagset_format, self._textbuffer.get_start_iter(), _raw_bytes
        )
      else:
        self._textbuffer.set_text(_raw_bytes.decode("utf-8", errors="replace"))  # Fallback to plain UTF-8 text.
    finally:
      self._loading_file = False

    self.set_title(self._current_file + " - " + NAME)
    self._sync_sidebar_to_cursor()


  def _on_open(self, _widget):
    #  Display a file chooser dialog and load the selected document.
    _dialog = Gtk.FileChooserDialog(
      title="Open Document", parent=self, action=Gtk.FileChooserAction.OPEN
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
      title="Save Document As", parent=self, action=Gtk.FileChooserAction.SAVE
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


  def _write_rtf(self, _filepath):
    #  Serialize the text buffer to RTF and write it to disk as UTF-8 bytes.
    _rtf_text = self._serialize_rtf()
    with open(_filepath, "wb") as _file_handle:
      _file_handle.write(_rtf_text.encode("utf-8"))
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
    _style_tag_set = (
      self._tag_bold, self._tag_italic, self._tag_underline,
      self._tag_left, self._tag_center, self._tag_right, self._tag_justify,
    )

    _current_state = (0, _default_half_points, 0, False, False, False)  # Track active RTF formatting state.
    _cursor_iter = self._textbuffer.get_start_iter()
    _end_iter = self._textbuffer.get_end_iter()

    while not _cursor_iter.equal(_end_iter):
      if _cursor_iter.starts_line():
        # Emit paragraph reset and alignment control word at the start of each line.
        if _cursor_iter.has_tag(self._tag_center):
          _body_chunks.append("\\pard\\qc ")
        elif _cursor_iter.has_tag(self._tag_right):
          _body_chunks.append("\\pard\\qr ")
        elif _cursor_iter.has_tag(self._tag_justify):
          _body_chunks.append("\\pard\\qj ")
        else:
          _body_chunks.append("\\pard\\ql ")

      _char = _cursor_iter.get_char()
      if sys.version_info[0] < 3 and isinstance(_char, str):
        _char = _char.decode("utf-8", errors="replace")  # Decode multi-byte UTF-8 str to unicode scalar.
      if _char == "\n":
        _body_chunks.append("\\par\n")  # Convert newline into RTF paragraph break.
      else:
        _font_index = 0
        _font_half_points = _default_half_points
        _colour_index = 0

        # Inspect character tags to resolve font table index, half-point size, and RGB colour index.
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

        # Emit RTF control words only when individual formatting attributes change.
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


  def _deserialize_rtf(self, _rtf_data):
    #  Parse an RTF document string and populate the text buffer with formatted text.
    _default_family, _default_points = self._get_default_font_info()
    _font_map = {0: _default_family}  # Map RTF \fN indices to font family names.
    _colour_map = {0: None}  # Map RTF \cfN indices to Gdk.RGBA instances.
    _font_cache = {}  # Cache created font tags by (family, size) key.
    _colour_cache = {}  # Cache created colour tags by (red, green, blue) key.

    _font_table_pos = _rtf_data.find("{\\fonttbl")  # Locate and parse RTF font table.
    if _font_table_pos != -1:
      _font_table_end = self._find_group_end(_rtf_data, _font_table_pos)
      _font_table_body = _rtf_data[_font_table_pos + 9:_font_table_end]
      _scan_index = 0
      while _scan_index < len(_font_table_body):
        if _font_table_body[_scan_index] == "{":
          _group_end = self._find_group_end(_font_table_body, _scan_index)
          _entry_text = _font_table_body[_scan_index + 1:_group_end]
          _font_tag_pos = _entry_text.find("\\f")
          if _font_tag_pos != -1:
            _digit_end = _font_tag_pos + 2
            while _digit_end < len(_entry_text) and _entry_text[_digit_end].isdigit():
              _digit_end += 1
            if _digit_end > _font_tag_pos + 2:
              _font_number = int(_entry_text[_font_tag_pos + 2:_digit_end])
              _semicolon_pos = _entry_text.find(";", _digit_end)
              _raw_name = _entry_text[_digit_end:_semicolon_pos] if _semicolon_pos != -1 else _entry_text[_digit_end:]
              _name_tokens = _raw_name.split()
              _family_words = [_word for _word in _name_tokens if not _word.startswith("\\")]  # Strip \fnil flags.
              if _family_words:
                _font_map[_font_number] = " ".join(_family_words)
          _scan_index = _group_end + 1
        else:
          _scan_index += 1
      _rtf_data = _rtf_data[:_font_table_pos] + _rtf_data[_font_table_end + 1:]  # Remove parsed font table.

    _colour_table_pos = _rtf_data.find("{\\colortbl")  # Locate and parse RTF colour table.
    if _colour_table_pos != -1:
      _colour_table_end = self._find_group_end(_rtf_data, _colour_table_pos)
      _colour_table_body = _rtf_data[_colour_table_pos + 10:_colour_table_end]
      _colour_entries = _colour_table_body.split(";")
      for _colour_index, _entry_text in enumerate(_colour_entries):
        if "\\red" in _entry_text:
          _red = self._extract_rtf_num(_entry_text, "\\red")
          _green = self._extract_rtf_num(_entry_text, "\\green")
          _blue = self._extract_rtf_num(_entry_text, "\\blue")
          _colour_map[_colour_index] = Gdk.RGBA(_red / 255.0, _green / 255.0, _blue / 255.0, 1.0)
      _rtf_data = _rtf_data[:_colour_table_pos] + _rtf_data[_colour_table_end + 1:]  # Remove parsed colour table.
    # Initialize mutable parser state dictionary.
    _state = {
      "bold": False,
      "italic": False,
      "underline": False,
      "font": _font_map.get(0, _default_family),
      "size": _default_points,
      "rgba": None,
      "align": self._tag_left,
    }
    _state_stack = []  # Stack for saving/restoring formatting state across { ... } groups.
    _offset = 0
    _total_length = len(_rtf_data)

    while _offset < _total_length:
      _char = _rtf_data[_offset]
      if _char == "{":
        _state_stack.append(dict(_state))  # Push current formatting state onto group stack.
        _offset += 1
      elif _char == "}":
        if _state_stack:
          _state = _state_stack.pop()  # Restore enclosing formatting state on group exit.
        _offset += 1
      elif _char in ("\r", "\n"):
        _offset += 1  # Ignore literal line breaks outside explicit \par control words.
      elif _char == "\\":
        _offset += 1
        if _offset < _total_length:
          _escape_char = _rtf_data[_offset]
          if _escape_char in ("\\", "{", "}"):
            self._insert_styled_char(_escape_char, _state, _font_cache, _colour_cache)  # Insert escaped literal.
            _offset += 1
          elif _escape_char == "u" and _offset + 1 < _total_length and (_rtf_data[_offset + 1].isdigit() or _rtf_data[_offset + 1] == "-"):
            # Decode \uN? Unicode character escape sequence (including negative 16-bit values) and skip '?'.
            _digit_end = _offset + 1
            if _rtf_data[_digit_end] == "-":
              _digit_end += 1
            while _digit_end < _total_length and _rtf_data[_digit_end].isdigit():
              _digit_end += 1
            _unicode_code = int(_rtf_data[_offset + 1:_digit_end])
            if _unicode_code < 0:
              _unicode_code += 65536  # Convert signed 16-bit RTF code point to unsigned Unicode scalar.
            _unicode_char = unichr(_unicode_code) if sys.version_info[0] < 3 else chr(_unicode_code)
            self._insert_styled_char(_unicode_char, _state, _font_cache, _colour_cache)
            _offset = _digit_end + (1 if _digit_end < _total_length and _rtf_data[_digit_end] == "?" else 0)
          else:
            # Scan alphabetic control word and optional signed numeric parameter.
            _word_end = _offset
            while _word_end < _total_length and _rtf_data[_word_end].isalpha():
              _word_end += 1
            _control_word = _rtf_data[_offset:_word_end]
            _param_end = _word_end
            while _param_end < _total_length and (_rtf_data[_param_end].isdigit() or _rtf_data[_param_end] == "-"):
              _param_end += 1
            _param_value = int(_rtf_data[_word_end:_param_end]) if _param_end > _word_end else None
            if _param_end < _total_length and _rtf_data[_param_end] == " ":
              _param_end += 1  # Consume single space delimiter terminating the control word.

            self._apply_rtf_control_word(
              _control_word, _param_value, _state, _font_map, _colour_map,
              _default_family, _default_points, _font_cache, _colour_cache
            )
            _offset = _param_end
      else:
        self._insert_styled_char(_char, _state, _font_cache, _colour_cache)  # Insert plain character with state.
        _offset += 1


  def _apply_rtf_control_word(
    self, _control_word, _param_value, _state, _font_map, _colour_map,
    _default_family, _default_points, _font_cache, _colour_cache
  ):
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
    elif _control_word == "plain":
      # Reset character formatting properties to document defaults.
      _state["bold"] = False
      _state["italic"] = False
      _state["underline"] = False
      _state["font"] = _font_map.get(0, _default_family)
      _state["size"] = _default_points
      _state["rgba"] = None
    elif _control_word == "par":
      # Emit newline carrying paragraph alignment without bleeding character styles.
      _paragraph_state = dict(_state)
      _paragraph_state["bold"] = False
      _paragraph_state["italic"] = False
      _paragraph_state["underline"] = False
      _paragraph_state["rgba"] = None
      self._insert_styled_char("\n", _paragraph_state, _font_cache, _colour_cache)


  def _insert_styled_char(self, _char, _state, _font_cache, _colour_cache):
    #  Insert a single character into the text buffer and apply tags matching the active RTF state.
    _default_family, _default_points = self._get_default_font_info()
    _insert_end = self._textbuffer.get_end_iter()
    _char_offset = _insert_end.get_offset()
    self._textbuffer.insert(_insert_end, _char)
    _start_iter = self._textbuffer.get_iter_at_offset(_char_offset)  # Iterator at start of inserted character.
    _end_iter = self._textbuffer.get_end_iter()  # Iterator immediately after inserted character.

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

    _rgba = _state["rgba"]
    if _rgba is not None:
      _colour_key = (_rgba.red, _rgba.green, _rgba.blue)
      if _colour_key not in _colour_cache:
        _colour_cache[_colour_key] = self._textbuffer.create_tag(None, foreground_rgba=_rgba)  # Cache colour tags.
      self._textbuffer.apply_tag(_colour_cache[_colour_key], _start_iter, _end_iter)
    self._raise_style_tags()


  #
  #  Common helper methods shared across editor features.
  #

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


  def _apply_font_string(self, _font_string):
    #  Parse a font description string and apply its family and point size to the selected text.
    _bounds = self._restore_selection_marks()
    if _font_string and _bounds:
      _font_desc = Pango.FontDescription.from_string(_font_string)
      self._apply_font_desc(_font_desc)


  def _apply_font_desc(self, _font_desc):
    #  Apply a Pango.FontDescription object to the active text selection.
    _bounds = self._restore_selection_marks()
    if _font_desc and _bounds:
      _family = _font_desc.get_family() or "Sans"
      _points = (_font_desc.get_size() / float(Pango.SCALE)) if _font_desc.get_size() > 0 else 12.0
      _start_iter, _end_iter = _bounds

      # Walk the selection to remove conflicting font family or point-size tags.
      _probe_iter = _start_iter.copy()
      while _probe_iter.compare(_end_iter) < 0:
        for _old_tag in _probe_iter.get_tags():
          if _old_tag.get_property("family-set") or _old_tag.get_property("size-set"):
            self._textbuffer.remove_tag(_old_tag, _start_iter, _end_iter)
        _probe_iter.forward_char()

      _font_tag = self._make_font_tag(_family, _points)
      self._textbuffer.apply_tag(_font_tag, _start_iter, _end_iter)
      self._raise_style_tags()  # Keep bold/italic/underline priority above newly created font tag.


  def _apply_colour_rgba(self, _rgba):
    #  Apply a Gdk.RGBA foreground colour tag across the currently selected text.
    _bounds = self._restore_selection_marks()
    if _rgba and _bounds:
      _start_iter, _end_iter = _bounds

      # Walk the selection to strip any existing foreground colour tags.
      _probe_iter = _start_iter.copy()
      while _probe_iter.compare(_end_iter) < 0:
        for _old_tag in _probe_iter.get_tags():
          if _old_tag.get_property("foreground-set"):
            self._textbuffer.remove_tag(_old_tag, _start_iter, _end_iter)
        _probe_iter.forward_char()

      _colour_tag = self._textbuffer.create_tag(None, foreground_rgba=_rgba)
      self._textbuffer.apply_tag(_colour_tag, _start_iter, _end_iter)


  def _apply_alignment(self, _tag):
    #  Apply an alignment tag across the selected range or the entire current line.
    _bounds = self._textbuffer.get_selection_bounds()
    if not _bounds:
      # Expand range to cover the full current line when no text is selected.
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

#
#  Main program entry point.
#

def _main():
  #  Parse command-line arguments inline, instantiate the editor window, and run the GTK main loop.
  _initial_file = None
  _arg_count = 1  # Skip argv[0] program name.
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
  _editor_window.show_all()
  Gtk.main()


if __name__ == "__main__":
  _main()

