# Simbrain Documentation - Guide for AI Assistants

This guide helps AI coding assistants work on Simbrain's user-facing documentation. The documentation is built with Jekyll using the Just the Docs theme and must stay synchronized with the Simbrain source code.

## Project Overview

User-facing documentation for Simbrain neural network simulator. Built with Jekyll + Just the Docs theme, deployed to https://www.simbrain.net/. Source code at https://github.com/simbrain/simbrain.

## Core Principle: Stay in Sync with Code

Documentation gets out of sync when code changes (terminology, features, parameters, UI). To stay current, reference the source code on GitHub when documenting features. Don't assume, discover what exists NOW.

## Finding Corresponding Code

When documenting a feature, find its implementation:

**GitHub URLs:**
- Main source: `https://github.com/simbrain/simbrain/tree/main/src/main/kotlin/org/simbrain/`
- Network features: `.../network/updaterules/`, `.../network/neurongroups/`, etc.
- Simulations: `.../custom_sims/RegisteredSimulations.kt`

**Key code patterns:**
- `@UserParameter` or `GuiEditable` - User-editable properties (document these)
- `enum class` - Dropdown options (document all values)
- `RULE_LIST` - Features available in UI (only document if in this list)
- `conditionallyEnabledBy` - Conditionally visible parameters

## Style Guide

**Front Matter:**
```yaml
---
title: Feature Name
layout: default
parent: Parent Page Name
published: true  # Set to false if not available in UI
---
```

- When an existing sidebar's child pages are alphabetized by `nav_order`, preserve that ordering when adding a page. Choose an order value that places the new title alphabetically without renumbering unrelated pages.

**Formatting:**
- Minimize bolding: only for parameter names and other list labels
- Don't bold first-use technical terms, algorithm steps, or descriptive prose
- Mark menu paths and menu items, including right-click items, as UI chips: `` `File > Open`{: .ui} ``, `` `Show unrolled view`{: .ui} ``. Give the full menu path when there is one
- Mark buttons in dialogs and panels with `{: .button}`: `` `Add coupling(s)`{: .button} ``. Italicize tab names, as in the *Recurrence* tab
- Write simulation references as full menu paths starting with `Simulations >`. The site styles these automatically, so a path missing the prefix is not styled
- Write keyboard shortcuts with `<kbd>`, one per key combination, joining modifiers with `+`: `<kbd>r</kbd>`, `<kbd>Shift+C</kbd>`, `<kbd>Cmd/Ctrl+E</kbd>`, `<kbd>Esc</kbd>`. Write letter keys lowercase and name Shift explicitly when it is part of the shortcut
- Chips are rendered at build time by `src/_plugins/ui_chips.rb`, which turns ` > ` into separators only in code marked `{: .ui}` or `{: .sim}`, or starting with `Simulations >`. Menu and simulation chips look the same. Unmarked inline code stays code
- Write math with MathJax (`$$...$$`), not backticks. Write sizes and shapes in plain text with ×, as in 3×28×28
- Avoid backticks for entity names in prose, including class names, component names, and model names. Prefer plain text or a link. Reserve inline code for commands, menu paths, file paths, code snippets, URLs, and text that must be copied exactly.
- Refer to a specific simulation by its full menu path in backticks, which renders as a pill. When the page already gives the folder path, the name alone can be a pill: "the `` `Scalar transforms`{: .sim} `` simulation"
- When pointing to several simulations in one folder, name the folder instead of listing each path: "use the simulations in `` `Simulations > Neuroscience > Gap junctions` ``" or "the two BPTT simulations in `` `Simulations > Backprop` ``"
- Link cross-references: `[tolerance](#tolerance)` not `**Tolerance**`
- Write UI labels and enum values exactly as the UI shows them (sentence case; see `simbrain/AGENTS.md`), without backticks unless the exact literal value is important
- Italicize the name of a setting, checkbox, or field in prose when the reader is told to find or change it, as in "check *Show trail*". Mention it in plain text otherwise. In parameter lists, the name stays a bold list label
- Omit label prefixes like "Properties:", "Note:", "Example simulation:"
- Link to parent pages with `.` not `index.html`
- Avoid em dashes (—) between phrases. Use commas, periods, or restructure
- Avoid headings beyond h3
- Keep lists minimal and focused
- Prefer narrative prose for exposition. Use lists mainly for parameters, menu or function inventories, step-by-step procedures, or other content that is inherently list-shaped.
- Avoid bolded bullets for explanatory prose
- Put brief pointers to relevant simulations or demos as a short standalone paragraph immediately after the introductory paragraph, formatted as a concise sentence such as `To get a feel for this, use \`Simulations > Category > Demo Name\`.`
- In code snippets, prefer existing `org.simbrain.util.SwingUtils.kt` dialog helpers over raw `JOptionPane` setup, and suggest adding a utility helper when one is missing
- In code snippets, do not use code comment separators of any kind, including `// ----- Section -----`, `// --- Section ---`, `// ========`, or `// ── Section ─────────────────`

**What to document:**
- All `@UserParameter` and `GuiEditable` properties
- All enum options
- When parameters are conditionally visible
- What the feature does (not implementation details)

**What NOT to document:**
- Default values or ranges (they change)
- Features not in RULE_LIST or registry
- Implementation details
- Specific simulations should not be documented here. The simulations/index.md page provides general info about the simulation framework. Specific simulations are documented internally in the corresponding .kt files.

**How much to write:**
Write what people look up or could not guess, and cut what the UI shows on its own.

- Keep concepts, what each parameter does, surprising behavior (such as a plot that does not refresh), and where to find things
- Cut lists of dialog panels, steps like "click Train to train", descriptions that restate an item's name, and "works like other programs" explanations
- Fold short feature lists into a sentence or two, and say each thing once: merge sections that overlap
- Keep a bolded list for settings, buttons, and other things to click, even short ones. Readers expect it. Consolidate obvious items within the list rather than turning it into prose
- Keep a plain sentence saying what a feature is good for, such as watching a group of neurons' relative activations in a bar chart
- Keep human-written passages with some personality, such as a framing question ("Conceptually, the sensor asks: ...") or a rationale for a design. Trim around them, cut them lightly, and keep their voice rather than flattening them into spec prose
- Short subsections, one per kind of input or option, often read more easily than one compressed paragraph
- Cut generic bullet lists of uses or benefits ("useful for: feature learning, pre-training, ...") and vague catch-all sections ("Properties and Parameters", "Usage Tips") that list things without saying anything specific. Fold any real content into prose, and check listed settings against the code, since such sections often describe settings that don't exist
- Don't describe UI positions ("from left to right"), which change
- Reference pages (menus, shortcuts, parameters) stay complete but terse. Walkthrough and feature pages can be cut harder

## Images

Default to no image. An image costs reading time and goes stale as the UI changes, so add one only when it makes a point the text cannot make quickly: a structure, a spatial relation, how something looks on the canvas, or a visual result.

- The best spot is a single image under the introductory paragraph that shows what the page is about, as on the wand tool and distance-based connections pages. Where a page's subject can be drawn, open with a schematic there. Put an image further down only when one passage needs it
- Prefer a small schematic SVG to a screenshot, in the style of `assets/images/couplingDiagram.svg`: dark gray strokes, sans-serif labels, few words, white background. Avoid color unless it encodes something
- A cropped canvas screenshot is fine when the point is what Simbrain draws, such as a neuron collection or a gap junction. Crop to the object and keep it current
- Use an animated GIF only when motion is the point, as with agent sensors
- Do not screenshot dialogs or property panels the text already describes, especially one whose Help button leads to the page
- Do not diagram implementation details, such as internal state machines
- Write alt text that states the point of the image, not just its subject
- Do not leave image TODOs in pages. Delete image files no page uses
- Generate SVG figures with a script in `scripts/` (`make_<name>_figure.py`, writing to `src/assets/images`), and change the figure by editing and rerunning its script. Keep UI snapshot definitions for screenshots in `scripts/snapshots/`

## Workflow

1. Read existing documentation to understand what needs updating
2. Check GitHub source code for the feature (use URLs above)
3. Extract user-facing info (parameters, enums, availability)
4. Update documentation to match code exactly
5. Verify using checklist below

## Verification Checklist

- [ ] All `@UserParameter` and `GuiEditable` parameters documented
- [ ] Conditionally visible parameters noted
- [ ] All enum options listed
- [ ] Terminology matches code
- [ ] Feature is in UI registry (or `published: false`)
- [ ] Links use `.` for parent pages
- [ ] Parameter names match code labels exactly
- [ ] Bolding is minimal (only parameter names and list labels)
- [ ] No label prefixes like "Properties:" or "Note:"
- [ ] Cross-references use links, not bold text

## Common Pitfalls

- Don't memorize component lists, check GitHub for current state
- Don't document features not in RULE_LIST or registry
- Don't document default values or ranges
- Match parameter terminology exactly to code
- Don't update simulations/index.md or any simulations documentation
- Don't over-bold text (first-use terms, algorithm steps, descriptive prose)
- Don't use em dashes between phrases
- Don't create manual "Available X Types" sections (Jekyll generates TOC)

## Documentation Template

```markdown
### Feature Name
Brief description

- **Property**: Description
- **Another Property**: Description

Additional information flows naturally without label prefixes.
```

Information should flow naturally. State things directly rather than prefixing with "Properties:", "Usage notes:", "Example simulation:", "Note:", "Tip:", or "Warning:".

## Resources

- [Simbrain Repository](https://github.com/simbrain/simbrain)
- [Just the Docs Theme](https://just-the-docs.github.io/just-the-docs/)
- Local dev server: `./dev-server.sh` (from src/)
- Optional deeper reference: `../doc_sync_guide.md` (if available) for a longer documentation-audit workflow. Treat it as supplemental process guidance, not the primary source of project conventions.
