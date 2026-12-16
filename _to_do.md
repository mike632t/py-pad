
I hope you are looking forward to a bit of a programming challenge and are ready to apply you mode advanced models to the problem

## Introduction

I want to continue the development of this project. I attach the source, a to do list, and my style guide.

Before writing any code, please:
- **Review the attached files and confirm you have loaded all coding conventions and workflow rules:** step-by-step delivery, one routine at a time labeled **New** or **Replacement**, base 6-space margin with 2-space nesting, `_leading_underscore` full descriptive variable names, single-entry/single-exit `_result`, structured loops without `break`/`continue`, explanatory prose comments, and Python 2.7/3 compatibility.
- **Analyze edge cases, GTK3 signal/lifecycle interactions, and RTF/print implications carefully** before proposing changes.

Shall we start with the next steps on the to do list (or let me know if you spot any edge cases in the current code first)?


## Coding Conventions & Workflow Rules

- **Provide all code changes step-by-step, one routine at a time**, clearly labelled as **New** or **Replacement**.
- **Python 2.7 & Python 3 compatible** (`# -*- coding: utf-8 -*-`, `_unichr` / `_unicode`).
- **Local variables** prefixed with `_` using full descriptive names; single-exit functions/methods (`_result = ...; return _result`).
- **Layout & Geometry Rules:** All measurements use **twips** (`96 DPI px = twips * 96 / 1440`, `72 DPI pt = twips / 20`, default tab = `720 twips`, list marker = `360 twips`, list text = `720 twips`). In `Gtk.TextView`, `tag.left_margin` replaces `textview.left_margin` (always include `_left_margin_px`) and line-1 `tabs` are relative to `left_margin + indent`. In `_on_print`, render list markers and body text as separate `Pango.Layout` entries (`indent = 0` on body) so tab stops stay positive. State exact px/pt equations before editing layout code.
- **Style Guide** Ask for style guide document if not provided.
- **Review the attached files and confirm you have loaded all coding conventions and workflow rules:** step-by-step delivery, one routine at a time labeled **New** or **Replacement**, base 6-space margin with 2-space nesting, `_leading_underscore` full descriptive variable names, single-entry/single-exit `_result`, structured loops without `break`/`continue`, explanatory prose comments, and Python 2.7/3 compatibility.

## Completed Work

- **Separated Document Model from GTK View (v0.5):**
  - [X] Added `_text_run` (text, font, size, bold, italic, underline, rgba) with run-merging (`normalize_runs`).
  - [X] Added `_paragraph` (alignment, list style, list start number, ordered runs).
  - [X] Added `_document_model` to manage text insertion, paragraph splitting/merging, range deletion, run/paragraph styling, style inheritance across empty paragraphs (`style_at`), and automatic list numbering (`bullet`, `dec`, `lcltr`, `ucltr`, `lcrm`, `ucrm`).
- **Deterministic GTK View & Tag Pooling (v0.5):**
  - [X] Replaced buffer-scanning with `_sync_view_from_model` and `_tag_cache` to reuse `Gtk.TextTag` instances without leaking anonymous tags.
  - [X] Added bidirectional coordinate mapping (`_iter_to_model_pos` / `_model_pos_to_iter`) so protected list markers cannot be edited or corrupted.
  - [X] Preserved vertical scroll position across full-buffer re-renders via `_vertical_adjust` / `_vertical_position` (`GLib.PRIORITY_LOW`) and kept the caret onscreen during arrow navigation via `_ensure_cursor_visible`.
- **WordPad List Behaviour & RTF List Support (v0.5 – v0.6):**
  - [X] Updated `_serialize_rtf` and `_deserialize_rtf` (`_parse_rtf_pn_group`, `_infer_list_from_pntext`, `_extract_rtf_group`) to save/load `bullet`, `dec`, `lcltr`, `ucltr`, `lcrm`, `ucrm`, and `\pnstartN` while ignoring `\pnlvlcont` and empty `{\pntext}` groups.
  - [X] Aligned list markers flush with `LEFT_MARGIN` using a `36px` hanging `Pango.TabArray` tab stop and matched marker font/size to the paragraph's active run.
  - [X] Implemented WordPad-matching `Enter`, `Backspace`, `Delete`, and `Left` arrow handling across list items (`_on_textview_key_press`, `_on_buffer_mark_set`, `insert_text`, and `delete_range`).
- **Undo / Redo Stack & Edit Menu Accelerators (v0.6.0013 – v0.6.0014):**
  - [X] Added `_undo_stack` / `_redo_stack` (`_clone_paragraphs`, `push_undo`, `undo`, `redo`, `can_undo`, `can_redo`) to `_document_model`.
  - [X] Added `Gtk.AccelGroup` and wired `_Undo` (`Ctrl+Z`), `_Redo` (`Ctrl+Y`), `Cu_t` (`Ctrl+X`), `_Copy` (`Ctrl+C`), `_Paste` (`Ctrl+V`), `Select _All` (`Ctrl+A`), `_New` (`Ctrl+N`), `_Open...` (`Ctrl+O`), `_Save` (`Ctrl+S`), `_Print...` (`Ctrl+P`), `E_xit` (`Ctrl+Q`), and `_Find...` (`Ctrl+F`).
  - [X] Added `_schedule_view_sync` (`GLib.idle_add` at `GLib.PRIORITY_HIGH_IDLE`) to defer buffer rebuilds out of `insert-text` / `delete-range` signal handlers, resolving multi-item list deletion crashes and subsequent `Delete` key stability.
  - [X] Verified Undo/Redo coverage across all edit and formatting actions and removed unused dead methods (`_make_color_icon`, `_on_bullet_toggled`, `_on_color_set`, `_on_insert_datetime`).
- **Rich Multi-Page Printing, Theme Icon Sizing & Justify Toolbar Button (v0.6.0015 – v0.6.0016):**
  - [X] Fixed `_on_print` using `gi.require_version("PangoCairo", "1.0")` and `PangoCairo.show_layout`, rendering multi-page documents with full font, size, bold/italic/underline, color, alignment, and hanging list indentation support (plus XML control character sanitization and UTF-8 byte-length handling).
  - [X] Updated `_create_toolbar`, `_create_format_toolbar`, and `_make_list_icon` to inherit the active GTK3 theme's toolbar icon size (`_toolbar.get_icon_size()` -> `self._toolbar_pixel_size`, defaulting to `24px` / `LARGE_TOOLBAR`).
  - [X] Added `_make_menu_item` using `Gtk.ImageMenuItem` (`set_always_show_image(False)`) so menu icons sit flush in the left gutter and automatically honour desktop `gtk-menu-images` (`org.mate.interface menus-have-icons`).
  - [X] Added the missing `"format-justify-fill"` (`Justify`) radio button to `_create_format_toolbar` and expanded abbreviated variable names across the code base.

## Completed (through 0.6.0023)

- **Paragraph Indentation Support:**
  - [X] Added left and first-line paragraph indentation (`\li` / `\fi`) to `_paragraph`, `_serialize_rtf` / `_deserialize_rtf`, `_sync_view_from_model`, `_on_print`, and toolbar/dialog controls.
- **Undo / Redo Toolbar & Word-Level Coalescing:**
  - [X] Grouped consecutive character insertions and deletions into word-level undo steps instead of single-character snapshots using `_coalesce_key` (`("insert_word", _para_index)` and `("delete_word", _para_index)`) on `_push_undo`, with resets on `_undo`, `_redo`, `_clear`, and manual caret moves in `_on_buffer_mark_set`.
  - [X] Synchronized `_button_undo` and `_button_redo` sensitivity with `_menu_undo` and `_menu_redo`.
- **Rich Copy, Cut, and Paste:**
  - [X] Preserved paragraph metadata (`align`, `list_style`, `list_start`, `left_indent`, `first_indent`) and cloned `_text_run` slices across `Ctrl+C`/`Ctrl+V`, `Edit` menu actions, and `Gtk.TextView` context-menu clipboard signals, alongside `_on_paste_text` for unformatted paste.
- **Find and Replace:**
  - [X] Implemented `_find_match`, `_find_step`, `_replace_step`, `_on_find_dialog` (`Ctrl+F`), and `_on_replace_dialog` (`Ctrl+H`) with directional `Previous` / `Next` arrow buttons, `Case sensitive` toggle, wrap-around boundary prompts, and `Search -> Find Next` (`Ctrl+G`) / `Find Previous` (`Ctrl+Shift+G`).
- **Formatting Actions & Accelerators:**
  - [X] Fixed run-boundary lookup in `_document_model._style_at` so bold, italic, and underline toggle cleanly both on and off.
  - [X] Bound `Ctrl+B`, `Ctrl+I`, and `Ctrl+U` to the formatting toolbar toggle buttons.

## Completed (through 0.6.0023)

-  **Fix bugs fixes**
  - [X] Escape `\`, `{`, and `}` when writing `_font_name` in `_serialize_rtf`, and update `\colortbl` parsing in `_deserialize_rtf` so RTF files with a non-default color entry at index `0` (no leading `;`) are parsed cleanly.
  - [X] List indent does not match first tab position — fixed across `_setup_tags`, `_sync_view_from_model`, `_deserialize_rtf`, `_serialize_rtf`, and `_on_print`.

## To Do

-  **Fix bugs and edge cases:**
  - [ ] Expose `_on_paste_text` in `_create_menubar` and `self._accel_group` (for example, `Edit -> Paste Unformatted` on `Ctrl+Shift+V`), since the method is already implemented on `_py_pad` without a UI binding.
  - [ ] Pass `_para.left_indent` and `_para.first_indent` when creating `_new_para` in `_document_model._insert_text` so pressing `Enter` preserves paragraph indentation on the new line.
  - [ ] Remove the `continue` statement in `_document_model._apply_run_style` when `_sel_from >= _sel_to` to follow the structured-loop rule against `break`/`continue`.
  - [ ] Guard `open(_path, "rb")` in `_load_file` against `IOError`/`OSError` for missing or unreadable files, and decide whether to keep `_on_open` clearing `self._model` and `self._current_file` before `Gtk.FileChooserDialog` runs (intentional v0.2 behavior) or defer reset until OK.

-  **Tabs Tabs tops and a Tab bar:**
  - [ ] Tab stops
  - [ ] Tab bar below formatting toolbar showing tap positions

-  **Optional subscript and superscript support:**
  - [ ] Add mutually exclusive `script` (`"none"`, `"sub"`, `"super"`) styling on `_text_run`.
  - [ ] Add Windows 7 WordPad-style toolbar buttons (`x₂` and `x²`) with `Ctrl+=` and `Ctrl+Shift+=` (`Ctrl++`) shortcuts, Pango baseline/size rendering, and `\sub` / `\super` / `\nosupersub` RTF round-trip support.

-  **Zero-Dependency Optional Spellcheck (`GtkSpell`):**
  - [ ] Wrap `gi.require_version("GtkSpell", "3.0")` in a `try/except` to attach live red-underline spellchecking to `self._textview` when `gir1.2-gtkspell3-3.0` is installed, while falling back cleanly when absent.

- **Pagination Alignment** *(before Page Breaks & Headers/Footers)*:
  - [ ] Set `cairo.HintMetrics.OFF` on `Gtk.TextView`'s `Pango.Context` so screen line heights and wrapping match 72-DPI print metrics without integer-pixel drift.
  - [ ] Extract a shared `Pango.Layout` pagination helper used by both editor page-break indicators and `_on_print` so page breaks match identically across screen, Print Preview, and hardcopy.

-  **Headers, footers, and explicit `\page` breaks:**
  - [ ] Parse, serialize, and paginate RTF headers, footers, and hard page breaks across editor view and print/preview output.

-  **Nested Tables:**
  - [ ] Parse, serialize, and display nested tables with and without borders
  - [ ] Cell formatting (shading and borders).

-  **Caja & File Manager Integration (`.desktop` + MIME):**
  - [ ] Drop a `py-pad.desktop` file into `~/.local/share/applications/` with `MimeType=application/rtf;text/rtf;` so Caja and Raspberry Pi OS's file manager associate `.rtf` files with `py-pad` for double-click opening.

