
## Guardrails

Before writing any code, please:
* **Review the attached files and confirm you have loaded all coding conventions and workflow rules:** step-by-step delivery, one routine at a time labelled **New** or **Replacement**, with 2-space nesting, `_leading_underscore` full descriptive variable names, single-entry/single-exit `_result`, structured loops without `break`/`continue`, explanatory prose comments, and Python 2.7/3 compatibility.
* **Analyse the existing source code for **real** edge cases, GTK3 signal/lifecycle interactions, and RTF/print implications** before proposing changes—report only issues verified in the attached source, citing the exact routine name and line number for each.
* **Identify integration edge cases for the planned feature** across the existing architecture (document model cloning/undo-redo, `_tag_cache` and view rebuilds, toolbar/shortcut synchronization, copy/paste serialization, RTF round-trip parsing, and 72-DPI print layout).

Shall we start with the next steps on the to do list (or let me know if you spot any edge cases in the current code first)?


## Coding Conventions & Workflow Rules

* **Provide all code changes step-by-step, one routine at a time**, clearly labelled as **New** or **Replacement**.  Code should be provided in sections less then 115 lines long to avoid overflowing the textbox..
* **Python 2.7 & Python 3 compatible** (`# -*- coding: utf-8 -*-`, `_unichr` / `_unicode`).
* **Local variables** prefixed with `_` using full descriptive names; single-exit functions/methods (`_result = ...; return _result`).
* **Layout & Geometry Rules:** All measurements use **twips** (`96 DPI px = twips * 96 / 1440`, `72 DPI pt = twips / 20`, default tab = `720 twips`, list marker = `360 twips`, list text = `720 twips`). In `Gtk.TextView`, `tag.left_margin` replaces `textview.left_margin` (always include `_left_margin_px`) and line-1 `tabs` are relative to `left_margin + indent`. In `_on_print`, render list markers and body text as separate `Pango.Layout` entries (`indent = 0` on body) so tab stops stay positive. State exact px/pt equations before editing layout code.
* **GTK3 Layout & Signal Architecture:** Uses `_page_text_view(Gtk.TextView)` overriding `do_get_preferred_width()` inside `self._page_box` (`Gtk.Box`) plus a deferred `GLib.idle_add` resize pass in `_sync_view_from_model` so paper-size changes re-wrap text and update `Gtk.ScrolledWindow` vertical scroll bounds; `Gtk.TextBuffer` `"insert-text"` and `"delete-range"` stop native emission and rebuild via `_schedule_view_sync` (with `"delete-range"` already deleting active selections during overwrite typing).
* **Style Guide** Ask for style guide document if not provided.
* **Review the attached files and confirm you have loaded all coding conventions and workflow rules:** step-by-step delivery, one routine at a time labeled **New** or **Replacement**, with 2-space nesting, `_leading_underscore` full descriptive variable names, single-entry/single-exit `_result`, structured loops without `break`/`continue`, explanatory prose comments, and Python 2.7/3 compatibility.



### Coding & Workflow Rules (Resume Context)
* **Target File:** `py-pad.py` (Python 2.7 & Python 3 compatible, GTK 3).
* **Delivery:** Step-by-step, **one routine at a time**, clearly labelled **New** or **Replacement**, anchored by surrounding function names/context (no line numbers).
* **Formatting & Style:** with **2-space nesting**; local variables prefixed with `_` (`_leading_underscore`); single-entry/single-exit functions (`_result = ...; return _result`); structured loops without `break` or `continue`; prose comments explaining intent; layout units in **twips** (`720 twips` = 0.5 in, `360 twips` = 0.25 in, `20 twips` = 1 pt).


## Completed Work


* **Separated Document Model from GTK View (v0.5):**
  * [X] Added `_text_run` (text, font, size, bold, italic, underline, rgba) with run-merging (`normalize_runs`).
  * [X] Added `_paragraph` (alignment, list style, list start number, ordered runs).
  * [X] Added `_document_model` to manage text insertion, paragraph splitting/merging, range deletion, run/paragraph styling, style inheritance across empty paragraphs (`style_at`), and automatic list numbering (`bullet`, `dec`, `lcltr`, `ucltr`, `lcrm`, `ucrm`).

* **Deterministic GTK View & Tag Pooling (v0.5):**
  * [X] Replaced buffer-scanning with `_sync_view_from_model` and `_tag_cache` to reuse `Gtk.TextTag` instances without leaking anonymous tags.
  * [X] Added bidirectional coordinate mapping (`_iter_to_model_pos` / `_model_pos_to_iter`) so protected list markers cannot be edited or corrupted.
  * [X] Preserved vertical scroll position across full-buffer re-renders via `_vertical_adjust` / `_vertical_position` (`GLib.PRIORITY_LOW`) and kept the caret onscreen during arrow navigation via `_ensure_cursor_visible`.

* **WordPad List Behaviour & RTF List Support (v0.5 – v0.6):**
  * [X] Updated `_serialize_rtf` and `_deserialize_rtf` (`_parse_rtf_pn_group`, `_infer_list_from_pntext`, `_extract_rtf_group`) to save/load `bullet`, `dec`, `lcltr`, `ucltr`, `lcrm`, `ucrm`, and `\pnstartN` while ignoring `\pnlvlcont` and empty `{\pntext}` groups.
  * [X] Aligned list markers flush with `LEFT_MARGIN` using a `36px` hanging `Pango.TabArray` tab stop and matched marker font/size to the paragraph's active run.
  * [X] Implemented WordPad-matching `Enter`, `Backspace`, `Delete`, and `Left` arrow handling across list items (`_on_textview_key_press`, `_on_buffer_mark_set`, `insert_text`, and `delete_range`).

* **Undo / Redo Stack & Edit Menu Accelerators (v0.6.0013 – v0.6.0014):**
  * [X] Added `_undo_stack` / `_redo_stack` (`_clone_paragraphs`, `push_undo`, `undo`, `redo`, `can_undo`, `can_redo`) to `_document_model`.
  * [X] Added `Gtk.AccelGroup` and wired `_Undo` (`Ctrl+Z`), `_Redo` (`Ctrl+Y`), `Cu_t` (`Ctrl+X`), `_Copy` (`Ctrl+C`), `_Paste` (`Ctrl+V`), `Select _All` (`Ctrl+A`), `_New` (`Ctrl+N`), `_Open...` (`Ctrl+O`), `_Save` (`Ctrl+S`), `_Print...` (`Ctrl+P`), `E_xit` (`Ctrl+Q`), and `_Find...` (`Ctrl+F`).
  * [X] Added `_schedule_view_sync` (`GLib.idle_add` at `GLib.PRIORITY_HIGH_IDLE`) to defer buffer rebuilds out of `insert-text` / `delete-range` signal handlers, resolving multi-item list deletion crashes and subsequent `Delete` key stability.
  * [X] Verified Undo/Redo coverage across all edit and formatting actions and removed unused dead methods (`_make_color_icon`, `_on_bullet_toggled`, `_on_color_set`, `_on_insert_datetime`).

14 Dec 26

* **Rich Multi-Page Printing, Theme Icon Sizing & Justify Toolbar Button (v0.6.0015 – v0.6.0016):**
  * [X] Fixed `_on_print` using `gi.require_version("PangoCairo", "1.0")` and `PangoCairo.show_layout`, rendering multi-page documents with full font, size, bold/italic/underline, color, alignment, and hanging list indentation support (plus XML control character sanitization and UTF-8 byte-length handling).
  * [X] Updated `_create_toolbar`, `_create_format_toolbar`, and `_make_list_icon` to inherit the active GTK3 theme's toolbar icon size (`_toolbar.get_icon_size()` -> `self._toolbar_pixel_size`, defaulting to `24px` / `LARGE_TOOLBAR`).
  * [X] Added `_make_menu_item` using `Gtk.ImageMenuItem` (`set_always_show_image(False)`) so menu icons sit flush in the left gutter and automatically honour desktop `gtk-menu-images` (`org.mate.interface menus-have-icons`).
  * [X] Added the missing `"format-justify-fill"` (`Justify`) radio button to `_create_format_toolbar` and expanded abbreviated variable names across the code base.

15 Sep 26

* **Paragraph Indentation Support:**
  * [X] Added left and first-line paragraph indentation (`\li` / `\fi`) to `_paragraph`, `_serialize_rtf` / `_deserialize_rtf`, `_sync_view_from_model`, `_on_print`, and toolbar/dialog controls.

16 Sep 26

* **Undo / Redo Toolbar & Word-Level Coalescing:**
  * [X] Grouped consecutive character insertions and deletions into word-level undo steps instead of single-character snapshots using `_coalesce_key` (`("insert_word", _para_index)` and `("delete_word", _para_index)`) on `_push_undo`, with resets on `_undo`, `_redo`, `_clear`, and manual caret moves in `_on_buffer_mark_set`.
  * [X] Synchronized `_button_undo` and `_button_redo` sensitivity with `_menu_undo` and `_menu_redo`.

* **Rich Copy, Cut, and Paste:**
  * [X] Preserved paragraph metadata (`align`, `list_style`, `list_start`, `left_indent`, `first_indent`) and cloned `_text_run` slices across `Ctrl+C`/`Ctrl+V`, `Edit` menu actions, and `Gtk.TextView` context-menu clipboard signals, alongside `_on_paste_text` for unformatted paste.

* **Find and Replace:**
  * [X] Implemented `_find_match`, `_find_step`, `_replace_step`, `_on_find_dialog` (`Ctrl+F`), and `_on_replace_dialog` (`Ctrl+H`) with directional `Previous` / `Next` arrow buttons, `Case sensitive` toggle, wrap-around boundary prompts, and `Search -> Find Next` (`Ctrl+G`) / `Find Previous` (`Ctrl+Shift+G`).

* **Formatting Actions & Accelerators:**
  * [X] Fixed run-boundary lookup in `_document_model._style_at` so bold, italic, and underline toggle cleanly both on and off.
  * [X] Bound `Ctrl+B`, `Ctrl+I`, and `Ctrl+U` to the formatting toolbar toggle buttons.

* **Bug fixes:**
  * [X] Escape `\`, `{`, and `}` when writing `_font_name` in `_serialize_rtf`, and update `\colortbl` parsing in `_deserialize_rtf` so RTF files with a non-default color entry at index `0` (no leading `;`) are parsed cleanly.
  * [X] List indent does not match first tab position — fixed across `_setup_tags`, `_sync_view_from_model`, `_deserialize_rtf`, `_serialize_rtf`, and `_on_print`.
  * [X] Expose `_on_paste_text` in `_create_menubar` and `self._accel_group` (for example, `Edit -> Paste Unformatted` on `Ctrl+Shift+V`), since the method is already implemented on `_py_pad` without a UI binding.
  * [X] Pass `_para.left_indent` and `_para.first_indent` when creating `_new_para` in `_document_model._insert_text` so pressing `Enter` preserves paragraph indentation on the new line.

* **File Type:**
  * [X] Filter on RTF files when loading treat all other file types as plain text when loading and saving.

* **Indentation:**
  * [X] Add icons to the format toolbar on allow the user to increase or decrease the indentation of a paragraph.

17 Dec 26

* **Bug Fix:**
  * [X] Document workspace is resized correctly when page size is changed.
  * [X] Update the document workspace immediately if the page size or layout are modified in print preview (not just when print preview is closed).

* **Rationalise formatting menu:**
  * [X] Combine bullet style and numbering into a single list entry.
  * [X] Add Page format item to set page size and layout

* **Bug Fix:**
  * [X] Fix double-deletion bug when typing over an active text selection.

* **Subscript and superscript:**
  * [X] Add mutually exclusive `script` (`"none"`, `"sub"`, `"super"`) styling on `_text_run`.
  * [X] Add toolbar buttons (`x₂` and `x²`) with `Ctrl+=` and `Ctrl+Shift+=` (`Ctrl++`) shortcuts,

* **Spellcheck (`GtkSpell`):**
  * [X] Wrap `gi.require_version("GtkSpell", "3.0")` in a `try/except` to attach live red-underline spellchecking to `self._textview` when `gir1.2-gtkspell3-3.0` is installed, while falling back cleanly when absent.

18 Dec 26

* **Strikethrough and hidden text**
  * [x] Add `strike` and `hidden` boolean attributes on `_text_run`, Font dialog checkboxes, RTF `\strike` / `\v` serialization, and print markup.

* **Subscript and superscript:**
  * [X] Remove icons from toolbar

* Metadata Round-Trip:
  * [X] Preserve \info and safe header destination groups verbatim into self._model.rtf_header_extra in _deserialize_rtf so document metadata survives save/reopen without leaking across File -> New.

* Paste unformatted:
  * [X] Connect populate-popup to _on_context_popup to insert a Paste Unformatted menu item directly below Paste in the editor right-click menu.

* Bug Fix:
  * [X] Refresh Gtk.TextView line layout at the end of _sync_view_from_model so pressing Enter on an indented paragraph positions the cursor at the inherited indent immediately.

* Bug Fix:
  * [X] Preserve character formatting (such as strikethrough) during compound user-action replacements (e.g. GtkSpell spelling corrections) by capturing the deleted span's style in _on_buffer_delete_range and clearing it on _on_buffer_end_user_action.

* Toolbar Layout & Overflow Labels:
  * [X] Move the Text Colour button to the final position on the formatting toolbar.
  * [X] Add .set_label(...) to buttons on both the standard and formatting toolbars so narrow-window overflow menus display readable text labels.

19 Dec 26

* Bug Fix:
  * [X] Strip `gtkspell-misspelled` via `_on_buffer_apply_tag` on tokens containing digits or mixed normal/sub/superscript runs and guard right-clicks (`_on_textview_button_press`) on non-Latin modifier symbols so GTK spell doesn't crash while allowing valid accented words (`café`, `naïve`) and catching typos like (`cefé`).
  * [X] Normalize Unicode superscript/subscript modifier glyphs back to ASCII in `_on_paste_text` (**Paste Unformatted**, `Ctrl+Shift+V`) while keeping standard paste (`Ctrl+V`) lossless.
  * [X] Preserve exact post-delete insertion positions (`_user_action_insert_pos`) and trigger `recheck_all()` on idle after compound `GtkSpell` right-click replacements so corrected words stay in place and remaining document underlines stay active.

* **Paragraph Spacing & Line Spacing:**
  * [X] Added `space_before` (`\sbN`), `space_after` (`\saN`), `line_spacing` (`\slN\slmult1`, in 240ths of a line), `right_indent` (`\riN`), `page_break_before` (`\pagebb`), `keep` (`\keep`), and `keep_next` (`\keepn`) to `_paragraph` and `_document_model` (`_clone_paragraphs`, `_apply_paragraph_style`, `_insert_text`, `_on_copy`, `_on_paste`).
  * [X] Rendered paragraph spacing (`pixels_above_lines`, `pixels_below_lines`) and line spacing (`pixels_inside_wrap`) in `_sync_view_from_model` (96 DPI) and `_on_print` / Print Preview (72 DPI), and round-tripped them through `_serialize_rtf` and `_apply_rtf_word`.
  * [X] Added **Single (1.0)**, **1.5**, and **Double (2.0)** line-spacing radio buttons with Cairo icons (`_make_line_spacing_icon`) to `_create_format_toolbar` before Bold, synced to the cursor in `_sync_toolbar_to_cursor`.
  * [X] Updated **Format -> Paragraph...** (`_on_paragraph_dialog`) with two aligned columns (**Indentation** + **Alignment** `"Centre"` on the left, **Spacing** `Before`, `After`, and `Line spacing` on the right), delta-only application across multi-paragraph selections, and `520` px default width matched across **Font**, **Paragraph**, and **Bullets and Numbering** dialogs.

* **Dialog Layout & Cross-Distro Alignment:**
  * [X] Updated **Format -> Paragraph...** (`_on_paragraph_dialog`) with two aligned columns (**Indentation** + **Alignment** `"Centre"` on the left, **Spacing** `Before`, `After`, and `Line spacing` on the right), delta-only updates across multi-paragraph selections, `520` px default width matched across **Font**, **Paragraph**, and **Bullets and Numbering** dialogs, and a custom right-aligned `_button_row` (`92` px Cancel/OK buttons) inside `_content` so the right edge of **OK** aligns flush with the right-hand controls across both Raspberry Pi OS and Debian.

* **Bug Fix:**
  * [X] Use live `self._model.margin_top` (converted from twips to 96-DPI pixels) and clamp scroll bounds in `_ensure_cursor_visible` so caret auto-scrolling tracks Page Setup margin changes accurately.

* **Tab Stops & Interactive Ruler:**
  * [X] Added per-paragraph `tab_stops` (`(position_twips, align)` for tabs across `_paragraph`, `_document_model`, internal copy/paste, and RTF serialization/deserialization (`\txN`, `\tqc`, `\tqr`, `\tqdec`).
        Note - All tabs are treated as left tabs (a Gtk TextView limitation).
  * [X] Added interactive horizontal ruler bar (`View -> Ruler`) with tab-alignment selector button, click-to-place, horizontal drag, right-click alignment cycling, and vertical drag tear-off removal.
  * [X] Rendered custom tab stops in both the 96-DPI editor (`_build_tabs` / `_sync_view_from_model`) and 72-DPI Print / Print Preview (`_on_print`), and added `Format -> Tabs...` (`_on_tabs_dialog`).

* **Toolbar:**
  * [X] Update font from cursor position.  Don't display font name if is is unknown.

21 Dec 26

* **Fonts:**
  * [X] Update font from cursor position.  Don't display font name if is is unknown.



* **Styles:**
  * [X] Added predefined styles (Normal, Heading 1, Heading 2, Heading 3, Title, SubTitle, Quote, Code , and List) - defining the including font, font size, line spacing, indentation, numbering, attributes (bold italic underline), and tab stops for each.
  * [X] Additional styles can be defined in a document and any styles are stored with each document when it is saved

22 Dec 26

* **Styles:**
  * [X] Predefined and document-loaded paragraph styles merged into self._model.styles with \snextN and next_style transitions on Enter.
  * [X] Format -> Style... tabbed dialog (Font, Paragraph, List & Tabs) supporting modifying existing styles, creating new styles via "New Style...", deleting custom styles, strikethrough, and RTF  \stylesheet round-tripping. List indentation steps in 0.50" (720 twips) increments down to -0.50" (-720 twips); plain paragraphs step in 0.25" (360 twips).

26 Dec 26

* **Styles, Inheritance & Pagination Options:**
  * [X] Added `\sbasedonN` parent-style parsing/serialization and cascading `based_on` property inheritance in `_commit_style_dialog` so modifying a parent style updates un-overridden child styles and paragraphs while keeping inline character overrides intact.
  * [X] Added **Pin style** checkbox (`\snextN` = self vs. `Normal`) to the Style dialog's **Paragraph** tab, reverting to `Normal` on a second `Enter` when pressing `Enter` on an empty pinned paragraph.
  * [X] Added **Keep with next** (`\keepn`) and **Page break before** (`\pagebb`) checkboxes to both **Format -> Paragraph...** and the Style dialog's **Paragraph** tab, with full `{\stylesheet ...}` round-trip serialization.
  * [X] Preserved named paragraph styles (`style_name`) across direct inline emphasis (`bold`, `italic`, `underline`, `strike`, `script`, `hidden`, `rgba`), indentation, spacing, and tab-stop overrides while resetting `style_name` on font, size, alignment, or list-mode changes.
  * [X] Applied active style font/size tags to empty styled paragraphs in `_sync_view_from_model` and `_serialize_rtf` so empty lines match caret height and RTF output.

* **Colour Chooser**
  * [X] Unified toolbar and Style dialog colour selection via `_choose_text_color` with an **Automatic (default black)** checkbox (`rgba = None`).

* **Undo/Redo**
  * [X] Snapshotted `self.styles`, `default_font`, and `default_size` inside `_push_undo`, `_undo`, and `_redo`, refreshing `_style_combo` on undo/redo.

* **Bug Fix:**
  * [X] Fixed duplicate `\viewkind1` header emission when re-saving loaded RTF documents.
  * [X] Loaded paragraph properties (tab stops, indents, alignment, spacing, and list settings) onto the paragraph when `\sN` is parsed in `_apply_rtf_word`.
  * [X] Hardened `\uN` Unicode escape bounds checking across both body text and stylesheet parsing to prevent crashes on invalid code points.
  * [X] Fixed new trailing paragraph caret height and horizontal alignment (`set_justification`) before typing begins.
  * [X] Locked toolbar Style and Font combo box widths (`Pango.EllipsizeMode.END`) so hover CSS no longer resizes them.
  * [X] Fixed tab stop positioning for indented and list paragraphs (`_build_tabs`) and refreshed the horizontal ruler on cursor movement.
  * [X] Fixed Print & Print Preview `right_indent` wrapping, list marker bold/italic inheritance, empty-line height (`\u200b`), `\pagebb` / `\keepn` pagination, direct Cairo preview drawing, and horizontal page centering.
  * [X] Renamed `_parse_rtf_pn_group()` to `_parse_rtf_numbering_group()` for clarity.

* **List Items**
  * [X] Added direct selection and independent formatting (font, size, bold, italic, colour) for list bullets and numbers (`\pnfN`, `\pnfsN`, `\pnb`, `\pni`, `\pncfN`), auto-clearing when matched to paragraph text.

* **Cut/Paste**
  * [X] Added `Shift+Delete` clipboard cut shortcut support alongside `Ctrl+X`.

* **Bug Fix:**
  * [X] Fixed `right_indent` wrapping, list marker bold/italic inheritance, empty-line height (`\u200b`), `\pagebb` / `\keepn` pagination, direct Cairo preview drawing, and horizontal page centering.

* **Font Dialog**
  * **Font Dialog (`Format -> Font...`):** Replaced `Gtk.FontChooserDialog` with a custom `520px` `Gtk.Dialog` (`_on_font_dialog`) sharing `_build_style_font_tab(None)`.
  * [X] Aligned Font dialog (`Format -> Font...`) with the Style dialog's Font tab (`_build_style_font_tab`), sharing the custom layout, font/size controls, formatting checkboxes, and Automatic/Custom colour swatch.

* **Bug Fix:**
  * [X] Fixed discrepancy between print preview and text view by measuring layouts via `Gtk.TextView`'s 96-DPI Pango context scaled to 72 DPI, applying list first-line indent/marker collision snapping, and enabling `HINT_METRICS_ON`.

* **Open File**
  * [X] Opens a new window if the filename specified on the command line doesn't exist but does create it until it is saved

* **Bug Fix:**
  * [X] **Tabs in List Items (`_build_tabs`, `_sync_view_from_model`):** Anchored list tab stops past `left_margin` while keeping stop `0` wide enough to clear the hanging marker and snapping line 1 forward to the next `0.5 in` (`720 twips`) grid stop only when the marker overflows.
  * [X] **Print & Print Preview (`_on_print`, `_create_paragraph_entries`):** Unified layout measurement with `Gtk.TextView`'s 96-DPI `Pango.Context` scaled by `0.75` onto 72-DPI Cairo pages with `cairo.HINT_METRICS_ON` and embedded list markers.

* **Cross-Platform Interoperability**
  * [X] Dual-Mode RTF List Export (`_build_rtf_list_tables`, `_serialize_rtf`): , emits RTF 1.5+ `{\*\listtable}` and `{\*\listoverridetable}` (`\levelnfc0`..`4`, `\levelnfc23` with cross-platform `\u8226 ?` bullet glyph, and `\levelstartatN`) alongside WordPad-compatible `{\*\pn ...}` and legacy `{\pntext ...}` fallback text so bulleted and numbered lists render identically in **Windows WordPad**, **LibreOffice Writer**, and **AbiWord**. Avoids registering unused `Symbol` font entries in `{\fonttbl}` when no bullet lists are present.
  * [X] RTF Importer (`_parse_rtf_list_tables`, `_deserialize_rtf`, `_apply_rtf_word`), added `_parse_rtf_list_tables` and `\lsN` support in `_apply_rtf_word` so `.rtf` files saved by **LibreOffice Writer** and **AbiWord** import list types, start numbers, marker styles, and hanging indentation cleanly. Added `\lndscpsxn` handling on import and automatic `\lndscpsxn` emission on export when `paper_width > paper_height`.
  * [X] RTF Header & Stylesheet Standards Compliance (`_build_rtf_stylesheet`, `_serialize_rtf`), added `\ansicpg1252` to the RTF file header.Added topological `based_on` sorting in `_build_rtf_stylesheet` so parent styles (`\sbasedonN`) are always emitted ahead of derived child styles.

## To Do

* **Ruler:**
  * **Interactive Indent Markers on Horizontal Ruler**: Add draggable first-line, hanging, and left/right indent triangles to `_ruler_bar`.

* **Print Preview & Print Pagination (`_on_print`):**
  * [ ] Render preview pages directly onto `_on_draw_preview`'s `cairo.Context` (avoiding `_context.set_cairo_context(...)` on `Gtk.PrintContext`) and center the sheet horizontally in the preview window.
  * [ ] Honour `page_break_before` (`\pagebb`), `keep_next` (`\keepn`), `right_indent` (`\riN`), and zero-width space empty-line height during 72-DPI print pagination.
  * [ ] **Explicit Manual Page Breaks (`\page`)**: Support inserting and rendering hard page breaks (`Ctrl+Enter` / `Insert -> Page Break`) in the editor view, RTF round-trip, and 72-DPI Print/Preview.

* **Headers, footers, and explicit `\page` breaks:**
  * [ ] Parse, serialize, and paginate RTF headers, footers, and hard page breaks across editor view and print/preview output.

* **Nested Tables:**
  * [ ] Parse, serialize, and display nested tables with and without borders
  * [ ] Cell formatting (shading and borders).

* ** Text Highlighting:**
  * [ ] Add bg_rgba attribute to _text_run (__init__, _clone, _same_style, _style_tuple) and update _document_model (_style_at, _apply_char_style, _insert_text) so highlight colours are sampled, applied, and preserved across typing and internal copy/paste.
  * [ ] Convert self._button_highlight to a Gtk.MenuToolButton split dropdown (one-click quick-apply active highlight colour, preset colour swatch menu, **None / Clear Highlight**, and **Custom Colour...** opening Gtk.ColorChooserDialog with a **Clear Highlight** button) and apply Pango background_rgba tags in _sync_view_from_model (keeping list markers unhighlighted).
  * [ ] Support \highlightN / \cbN (and \highlight0 / \cb0 / \plain resets) in \colortbl during RTF serialization and deserialization.
  * [ ] Render run highlight background colours during Print and Print Preview (_on_print / _on_draw_page).

* **Images:**
  * [ ] Copy/paste image?
  * [ ] Add a new menu `Insert -> Image`
  * [ ] PNG
  * [ ] BMP
  * [ ] SVG
  * [ ] JPG (maybe) what

* **Caja & File Manager Integration (`.desktop` + MIME):**
  * [ ] Drop a `py-pad.desktop` file into `~/.local/share/applications/` with `MimeType=application/rtf;text/rtf;` so Caja and Raspberry Pi OS's file manager associate `.rtf` files with `py-pad` for double-click opening.



# Stretch Goals

## Markdown Export (2-Phase Implementation Plan)

### Coding & Workflow Rules (Resume Context)
* **Target File:** `py-pad.py` (Python 2.7 & Python 3 compatible, GTK 3).
* **Delivery:** Step-by-step, **one routine at a time**, clearly labelled **New** or **Replacement**, anchored by surrounding function names/context (no line numbers).
* **Formatting & Style:** with **2-space nesting**; local variables prefixed with `_` (`_leading_underscore`); single-entry/single-exit functions (`_result = ...; return _result`); structured loops without `break` or `continue`; prose comments explaining intent; layout units in **twips** (`720 twips` = 0.5 in, `360 twips` = 0.25 in, `20 twips` = 1 pt).


### Phase 1: Named Paragraph Styles & RTF `{\stylesheet}` Persistence

#### 1. Style Definitions Table (Module-Level Constant `_PARAGRAPH_STYLES`)
Define an ordered list/dict of built-in styles with RTF `\sN` IDs, display labels, shortcuts, paragraph geometry, and run formatting:
* **`Normal`** (`\s0`, `Ctrl+Alt+0`): `font="Sans"`, `size=11.0`, `bold=False`, `italic=False`, `align="left"`, `left_indent=0`, `first_indent=0`, `extra_rtf=""`, `next_style="Normal"`
* **`Heading 1`** (`\s1`, `Ctrl+Alt+1`): `font="Sans"`, `size=18.0`, `bold=True`, `italic=False`, `align="left"`, `left_indent=0`, `first_indent=0`, `extra_rtf="\\keepn\\sa120\\sb240"`, `next_style="Normal"`
* **`Heading 2`** (`\s2`, `Ctrl+Alt+2`): `font="Sans"`, `size=14.0`, `bold=True`, `italic=False`, `align="left"`, `left_indent=0`, `first_indent=0`, `extra_rtf="\\keepn\\sa80\\sb200"`, `next_style="Normal"`
* **`Heading 3`** (`\s3`, `Ctrl+Alt+3`): `font="Sans"`, `size=12.0`, `bold=True`, `italic=False`, `align="left"`, `left_indent=0`, `first_indent=0`, `extra_rtf="\\keepn\\sa60\\sb160"`, `next_style="Normal"`
* **`Quote`** (`\s4`, `Ctrl+Alt+Q`): `font="Sans"`, `size=11.0`, `bold=False`, `italic=True`, `align="left"`, `left_indent=720`, `first_indent=0`, `extra_rtf="\\sa120"`, `next_style="Quote"`
* **`Code Block`** (`\s5`, `Ctrl+Alt+C`): `font="Monospace"`, `size=10.0`, `bold=False`, `italic=False`, `align="left"`, `left_indent=360`, `first_indent=0`, `extra_rtf=""`, `next_style="Code Block"`

#### 2. Model Updates (`_paragraph` & `_document_model`)
* **`_paragraph.__init__`:** Add `_style_name="Normal"` -> `self.style_name`.
* **`_document_model._clone_paragraphs`:** Copy `_para.style_name` into cloned `_paragraph` instances so Undo/Redo preserves paragraph styles.
* **`_document_model._insert_text`:** When splitting a paragraph on `u"\n"`, assign `next_style` from `_PARAGRAPH_STYLES` to the new trailing paragraph (so pressing `Enter` after `Heading 1/2/3` automatically switches the new paragraph to `Normal`, while `Quote` and `Code Block` continue in the same style).
* **`_document_model._apply_named_style(_start_para, _end_para, _style_name)` (New):** Applies the style's `style_name`, `align`, `left_indent`, `first_indent`, and `extra_rtf` to each paragraph in range, and updates all runs in those paragraphs (or sets `_pending_style` if the paragraph is empty) to match the style's `font`, `size`, `bold`, and `italic`.

#### 3. RTF Serialization & Deserialization (`_serialize_rtf`, `_deserialize_rtf`, `_apply_rtf_word`)
* **`_serialize_rtf`:**
  * Emit a standard `{\stylesheet ...}` group in the RTF header right after `{\colortbl ...}` defining `{\s0 ... Normal;}`, `{\s1 ... Heading 1;}`, `{\s2 ... Heading 2;}`, `{\s3 ... Heading 3;}`, `{\s4 ... Quote;}`, `{\s5 ... Code Block;}` (ensuring `"Monospace"` is registered in `\fonttbl` when `Code Block` is present).
  * Emit `\sN` immediately after `\pard` for every paragraph (`\s0` for `Normal`, `\s1` for `Heading 1`, etc.), alongside explicit `\fs`, `\b`, `\i`, `\li`, and `extra_rtf` so Word, LibreOffice, and WordPad all render it accurately.
* **`_deserialize_rtf` & `_apply_rtf_word`:**
  * Parse `{\stylesheet ...}` entries (`\s(\d+)... ([^;{}]+);`) into a `_style_map` (`{0: "Normal", 1: "Heading 1", ...}`), matching known names case-insensitively to `_PARAGRAPH_STYLES` (and falling back to `"Normal"` for unknown external style names while still preserving their explicit formatting).
  * Track `"style_name": "Normal"` in `_state` (resetting to `"Normal"` on `\pard`, updating on `\sN` when `N` is in `_style_map`, and storing onto `_paragraph.style_name` on `\par` and EOF).

#### 4. UI Controls & Keyboard Shortcuts (`_document_window`)
* **Format Bar:** Add a `Gtk.ComboBoxText` style selector (`self._combo_style`) at the far left of `_format_toolbar` (before the font selector), guarded by `self._updating_toolbar` and synced in `_update_toolbar_state` whenever the caret moves.
* **Format Menu & Accelerators:** Add a `Format -> Style` submenu with items and accelerators (`Ctrl+Alt+0`, `Ctrl+Alt+1`, `Ctrl+Alt+2`, `Ctrl+Alt+3`, `Ctrl+Alt+Q`, `Ctrl+Alt+C`) wired to `_on_style_selected(_style_name)`.

---

### Phase 2: Save Document as Markdown (via File Type Selection)(`File -> Save As...`)

#### 1. Model-to-Markdown Serializer (`_serialize_markdown(self)` — New)
Walk `self._model.paragraphs` and each paragraph's `_text_run` list to produce clean UTF-8 CommonMark / GitHub-Flavored Markdown:
* **Block-level mapping (`_para.style_name` & `_para.list_style`):**
  * `Heading 1` -> `# <inline_md>\n\n`
  * `Heading 2` -> `## <inline_md>\n\n`
  * `Heading 3` -> `### <inline_md>\n\n`
  * `Quote` -> `> <inline_md>\n\n`
  * `Code Block` -> Group consecutive `Code Block` paragraphs into a single fenced block (` ```\n<plain_lines>\n```\n\n `) without escaping inner code characters.
  * Bullet list (`list_style == "bullet"`) -> `<indent>* <inline_md>\n` (with `<indent> = "  " * max(0, _para.left_indent // 720)`), separated from surrounding non-list blocks by a blank line.
  * Ordered list (`dec`, `lcltr`, `ucltr`, `lcrm`, `ucrm`) -> `<indent><num>. <inline_md>\n` using `self._model._get_list_number(_para_index)` so custom `list_start` numbers are preserved.
  * `Normal` -> `<inline_md>\n\n` (skipping redundant trailing blank lines at EOF).
* **Inline run mapping (`_format_markdown_runs(self, _para)` — New):**
  * Escape unintended Markdown control characters (`\`, `` ` ``, `*`, `_`, `[`, `]`, leading `#`/`>`/`-`) in non-code runs.
  * Extract leading/trailing whitespace outside emphasis delimiters so `"bold "` becomes `**bold** ` rather than `**bold **`.
  * Apply inline formatting wrappers:
    * Monospace font (`_run.font.lower() in ("monospace", "courier", "courier new")`) -> `` `<text>` ``
    * Bold + Italic -> `***<text>***`, Bold -> `**<text>**`, Italic -> `*<text>*`
    * Strikethrough (`"\\strike"` in `_run.extra_rtf`) -> `~~<text>~~`
    * Underline (`_run.underline`) -> `<u><text></u>`
    * Script (`"sub"` / `"super"`) -> `<sub><text></sub>` / `<sup><text></sup>`

#### 2. Save / Save As File Type Integration (`_add_file_filters`, `_on_save_as`, `_save_to_path`)
* **`_add_file_filters`:** Add a `Markdown (*.md)` file filter (`*.md`, `*.markdown`, `text/markdown`) alongside `Rich Text (*.rtf)` and `All Files (*)` (keeping `File` menu clean without a separate export menu entry).
* **`_on_save_as` & `_save_to_path`:**
  * When the user selects the `Markdown (*.md)` filter in **Save As** (or types a `.md` / `.markdown` filename), automatically append `.md` if no extension was entered and serialize via `self._serialize_markdown().encode("utf-8")` instead of `_serialize_rtf()`.
  * Keep `self._current_file` pointing to the `.rtf` source path when saving to `.md` (or update cleanly if saving directly to `.md`) so subsequent `Ctrl+S` saves continue preserving full RTF formatting unless explicitly saving a `.md` file.


## User Interface Enhancements

### Phase 1: Toolbar Enhancement to Accommodate Styles (Classic Word-Style Layout)

To fit the **Style** dropdown comfortably without crowding narrow windows (inspired by classic Word formatting toolbars):
* **Format Bar (`_format_toolbar`) Left-to-Right Order:**
  1. **Style selector (`Gtk.ComboBoxText`):** `Normal`, `Heading 1`, `Heading 2`, `Heading 3`, `Heading 4`, `Quote`, `Code Block` (synced in `_update_toolbar_state`).
  2. **Font family selector (`Gtk.ComboBoxText`)** + **Font size selector (`Gtk.ComboBoxText`)**.
  3. **Inline character toggles:** **Bold**, **Italic**, **Underline**, **Subscript**, **Superscript**, and **Text Colour**.
  4. **Paragraph controls:** **Align Left / Center / Right / Justify**, **List (Bullet / Numbered)**, and **Increase / Decrease Indent**.
* **Optional Compact / 2-Row Split:** If the horizontal width exceeds compact window sizes, allow splitting into either a wider default window width (`~860–920 px`) or two clean Format rows:
  * **Row 1 (Character & Style):** `Style` | `Font` | `Size` | `B` `I` `U` `x₂` `x²` | `Colour`
  * **Row 2 (Paragraph & Lists):** `Align Left / Center / Right / Justify` | `Numbering` `Bullets` | `Decrease / Increase Indent`

### Phase 2: Subscript & Superscript Placement (Menus & Custom Font Dialog)

* **Format Menu (`Format -> Style` or directly under `Format -> Font...`):**
  * Add check menu items **`Sub_script`** (`Ctrl+=` or `Ctrl+Shift+B`) and **`Su_perscript`** (`Ctrl+Shift+=`) right below `Font...` in the `Format` menu (mutually exclusive: enabling one clears the other) so keyboard shortcuts and menu discovery work even when the Format Bar is hidden.
* **Custom Font Dialog (`_on_font_dialog`):**
  * Replace the stock `Gtk.FontChooserDialog` (which lacks script and colour controls) with a custom `Gtk.Dialog` (`_font_dialog`) containing:
    * **Font Family**, **Style (Regular / Bold / Italic / Bold Italic)**, and **Size** lists (or embedded `Gtk.FontChooserWidget`).
    * **Effects** frame with checkboxes for **Underline**, **Superscript**, and **Subscript** (mutually exclusive radio/checkbox pair) plus a **Text Colour** `Gtk.ColorButton`.
    * Live **Preview** box showing the combined font, size, colour, underline, and sub/superscript position.


## Save preferences

### Phase 1. Storage & Menu Entry
* **Config File:** Store user settings in .INI file under `GLib.get_user_config_dir()` (`~/.config/wordpad/wordpad.ini`), loaded on startup with safe defaults and saved automatically when clicking **OK** in Preferences.
* **Menu Entry:** Add a separator + **`_Preferences...`** (`Ctrl+,`) at the bottom of the **`Edit`** menu (`_create_menubar`).

### Phase 2. Tabbed Preferences Dialog (`_on_preferences_dialog`)
* **Tab 1 — General & Spellcheck:**
  * Default font family & size for new documents.
  * Default page size (A4 / Letter / etc.) and default margins.
  * Enable spellcheck on startup (`True`/`False`) and default spellcheck dictionary (`en_GB`, `en_US`, etc.).
* **Tab 2 — Paragraph Styles:**
  * Select any style (`Normal`, `Heading 1–4`, `Quote`, `Code Block`) and customize its **Font**, **Size**, **Bold**, **Italic**, **Alignment**, **Left Indent**, and **Space Before/After** (`\sb`/`\sa`), with a **Reset to Defaults** button.
  * Saved definitions override `_PARAGRAPH_STYLES` at runtime and serialize directly into `{\stylesheet ...}` when saving `.rtf` files.


* **Tab 3 — Font Translation (Windows/WordPad -> Linux):**  OPTIONAL prefer to load settings
  * Editable mapping table (`source_font -> target_font`) applied during `_deserialize_rtf` when a document's `\fonttbl` specifies a Windows font not installed on Linux:
    * `Arial` -> `Liberation Sans` (or `Sans`)
    * `Times New Roman` -> `Liberation Serif` (or `Serif`)
    * `Courier New` -> `Liberation Mono` (or `Monospace`)
    * `Calibri` -> `Carlito` (or `Sans`)
    * `Cambria` -> `Caladea` (or `Serif`)
    * `Segoe UI` / `Tahoma` / `Verdana` -> `Sans`
  * Optional checkbox: *"Only translate when source font is not installed locally"* (checked via Pango font family list) and *"Preserve original font name on RTF export"* if desired.

