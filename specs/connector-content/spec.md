# CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.business.craft-suite-api — craft-suite-api

Owner: craft-suite-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R073`, `SCION-CONNECTOR-CONTROL-R022`, `MEDULLA-TYPED-PACKS-R071.2`, `MEDULLA-TYPED-PACKS-R102.3`, `MEDULLA-TYPED-PACKS-R105`, `CONN-CRAFT-SUITE-API-APPS-R002`.

## Purpose and user stories

The `craft-suite-api` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own. The content covers the whole ArtCraft suite: one ontology file, one skill and a set of prompts for each app.

## User Scenarios & Testing

### User Story 1 - Find the skill for an app (Priority: P1)

An agent lists the server's resources and reads the skill of one app before it activates the app.

**Acceptance Scenarios**:

1. **Given** the default server, **When** the client lists `skill://` resources, **Then** it sees one skill for each of the nineteen apps (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`).
2. **Given** a skill, **When** the agent reads its tool table, **Then** every tool is named `<app>_<tool>` and exists in the app snapshot (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`).

### User Story 2 - Ask the graph about apps and use cases (Priority: P2)

A graph user asks which apps exist and which use cases each app supports.

**Acceptance Scenarios**:

1. **Given** the imported pack, **When** the user queries the class `:Application`, **Then** the result includes `:App` (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`).
2. **Given** the imported pack, **When** the user queries the class `:Task`, **Then** the result includes `:UseCase` (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`).

### User Story 3 - Keep content current after an app update (Priority: P3)

A maintainer updates an app and sees what changed.

**Acceptance Scenarios**:

1. **Given** a changed tool schema, **When** the live gate runs, **Then** it names the changed tool (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`).
2. **Given** an edited generated file, **When** CI runs the offline gate, **Then** it fails with the file name (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`).
7. **Given** the connector is configured, **When** the behaviour of row `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- A functionality names a tool that the snapshot lacks: generation fails (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`).
- A snapshot tool belongs to no functionality: the report lists it and the skill table still shows it (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`).
- An app has a source file and no snapshot: generation fails (`CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`).
- If `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` is not met, its proving test fails: pack extends only the core ontology.
- If `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` is not met, its proving test fails: the connector declares its whole surface.

## Requirements

- **FR-001**: Serve packaged content with no wiring. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001`.
- **FR-002**: Replace the stub with the core pack classes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002`.
- **FR-003**: Generate one ontology file for each app. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003`.
- **FR-004**: Generate one skill for each app. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`.
- **FR-005**: Generate prompts for each functionality. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005`.
- **FR-006**: Generate content from live tool snapshots. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`.
- **FR-007**: Gate generated content against drift. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007`.
- **FR-008**: Prove the pack imports cleanly. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`.
- **FR-009**: Ship the proven business workflows as skills, agent prompts and ontology contracts. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009`.
- **FR-010**: The component lifecycle is described in the ontology by reuse (rollup). Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2`.
- **FR-011**: Pack extends only the core ontology. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011`.
- **FR-012**: The connector declares its whole surface. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012`.
- **FR-013**: Anicraft Inspect Document Specialist agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014`.
- **FR-014**: Anicraft Render Frame Specialist agent: render a frame of the current scene as a PNG, exactly as exported. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015`.
- **FR-015**: Anicraft Run Command Specialist agent: run one engine command with its params and inspect the result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R016`.
- **FR-016**: Anicraft Run Script Specialist agent: run a sequence of commands in order, one result per step. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R017`.
- **FR-017**: ArtCraft Specialist agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R018`.
- **FR-018**: Brand Designer agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R019`.
- **FR-019**: Cadcraft Create Drawing Specialist agent: start a drawing, run drafting commands and render it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R020`.
- **FR-020**: Cadcraft Query Drawing Specialist agent: inspect a drawing and query its entities and texts. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R021`.
- **FR-021**: Cadcraft Script Drawing Specialist agent: drive the command line with a script and save the result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R022`.
- **FR-022**: Craft-Anything Gather Evidence Specialist agent: browse and record evidence, track unknowns and record settled findings. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R023`.
- **FR-023**: Craft-Anything Open Investigation Specialist agent: set the investigation brief, plan the steps and manage the open targets. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R024`.
- **FR-024**: Craft-Anything Write Report Specialist agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R025`.
- **FR-025**: Craft Suite Operator agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R026`.
- **FR-026**: Deckcraft Build Deck Specialist agent: start a presentation, add slides and text, then save. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R027`.
- **FR-027**: Deckcraft Export Deck Specialist agent: render a slide, check it, and export the deck. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R028`.
- **FR-028**: Deckcraft Insert Content Specialist agent: add shapes, charts and tables to the current slide. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R029`.
- **FR-029**: Designcraft Inspect Document Specialist agent: open a document and read its pages and stories. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R030`.
- **FR-030**: Designcraft Lay Out Document Specialist agent: start a document, place images and set story text. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R031`.
- **FR-031**: Designcraft Run Commands Specialist agent: look up engine commands and run them, alone or in a batch. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R032`.
- **FR-032**: Effectcraft Build Composition Specialist agent: open a project, inspect a composition and add effects. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R033`.
- **FR-033**: Effectcraft Keyframe Property Specialist agent: read a property and animate it with keyframes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R034`.
- **FR-034**: Effectcraft Script Project Specialist agent: drive the project through commands and scripts. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R035`.
- **FR-035**: Figcraft Batch Edits Specialist agent: apply several edits as one undo step and review them. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R036`.
- **FR-036**: Figcraft Create Figure Specialist agent: create layers, set their properties and save the document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R037`.
- **FR-037**: Figcraft Edit Layers Specialist agent: read, select and restyle layers of an open document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R038`.
- **FR-038**: Filmcraft Import And Sequence Specialist agent: import media and lay it into a sequence. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R039`.
- **FR-039**: Filmcraft Inspect Project Specialist agent: read the project, sequence and document state. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R040`.
- **FR-040**: Filmcraft Trim Sequence Specialist agent: run timeline commands and check the rendered frame. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R041`.
- **FR-041**: Gridcraft Analyse Data Specialist agent: read ranges, evaluate formulas and add tables and charts. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R042`.
- **FR-042**: Gridcraft Edit Workbook Specialist agent: open or start a workbook, write ranges and save it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R043`.
- **FR-043**: Gridcraft Run Commands Specialist agent: look up engine commands and spreadsheet functions and run commands. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R044`.
- **FR-044**: Lightcraft Develop Photo Specialist agent: import a photo, adjust its develop settings and export it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R045`.
- **FR-045**: Lightcraft Query Library Specialist agent: find and select photos in the library. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R046`.
- **FR-046**: Lightcraft Run Commands Specialist agent: look up engine commands and run them. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R047`.
- **FR-047**: Mailcraft Open Mailbox Specialist agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R048`.
- **FR-048**: Mailcraft Read Messages Specialist agent: list a folder's messages and read one in full. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R049`.
- **FR-049**: Mailcraft Save Mailbox Specialist agent: save the mailbox back to a .mailcraft file. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R050`.
- **FR-050**: Mailcraft Send Message Specialist agent: write and send a new message from an account. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R051`.
- **FR-051**: Marketing Asset Producer agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R052`.
- **FR-052**: Materialcraft Build Material Specialist agent: start a graph, add and connect nodes and set parameters. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R053`.
- **FR-053**: Materialcraft Export Material Specialist agent: open a package, render the material and export its outputs. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R054`.
- **FR-054**: Materialcraft Run Commands Specialist agent: look up engine commands and run them, alone or in a batch. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R055`.
- **FR-055**: Pdfcraft Add Bookmarks Specialist agent: build and adjust the bookmark outline of a document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R056`.
- **FR-056**: Pdfcraft Edit Pdf Specialist agent: inspect a PDF, run engine commands on it and check the render. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R057`.
- **FR-057**: Pdfcraft Extract Content Specialist agent: extract text and pages from a document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R058`.
- **FR-058**: Pdfcraft Fill Form Specialist agent: detect, fill and reset the fields of a PDF form. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R059`.
- **FR-059**: Pdfcraft Recognize Scans Specialist agent: run OCR on scanned pages and read the recognized text. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R060`.
- **FR-060**: Pdfcraft Redact Document Specialist agent: mark, apply and audit redactions in a document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R061`.
- **FR-061**: Photocraft Edit Image Specialist agent: open an image, inspect it, run engine commands and save the result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R062`.
- **FR-062**: Photocraft Export Document Specialist agent: export the active document or its layers to files. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R063`.
- **FR-063**: Photocraft Inspect Session Specialist agent: survey the open documents of the running session. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R064`.
- **FR-064**: Product Visualizer agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R065`.
- **FR-065**: Promo Video Editor agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R066`.
- **FR-066**: Sales Collateral Producer agent. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R067`.
- **FR-067**: Solidcraft Export Model Specialist agent: measure a design and export its bodies. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R068`.
- **FR-068**: Solidcraft Model Body Specialist agent: start a design, run modeling commands and look at the result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R069`.
- **FR-069**: Solidcraft Parameterize Design Specialist agent: add parameters to a design and verify their effect. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R070`.
- **FR-070**: Soundcraft Edit Session Specialist agent: run session commands and review the result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R071`.
- **FR-071**: Soundcraft Import And Save Specialist agent: import audio onto the session and save it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R072`.
- **FR-072**: Soundcraft Mix Session Specialist agent: start a session, inspect the tracks and bounce the mix. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R073`.
- **FR-073**: Texturecraft Export Textures Specialist agent: open a project, render the viewport and export the textures. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R074`.
- **FR-074**: Texturecraft Paint Mesh Specialist agent: start a project from a mesh, bake its maps and paint it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R075`.
- **FR-075**: Texturecraft Run Commands Specialist agent: look up engine commands and run them, alone or in a batch. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R076`.
- **FR-076**: Vectorcraft Create Illustration Specialist agent: draw shapes and paths, paint them and save the document. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R077`.
- **FR-077**: Vectorcraft Edit Selection Specialist agent: combine, transform and undo edits on the selection. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R078`.
- **FR-078**: Vectorcraft Export Artwork Specialist agent: export the document and check the rendered result. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R079`.
- **FR-079**: Wordcraft Format Document Specialist agent: inspect the document structure and apply formatting commands. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R080`.
- **FR-080**: Wordcraft Open And Review Specialist agent: open an existing document, read its text and save changes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R081`.
- **FR-081**: Wordcraft Write Document Specialist agent: start a document, type content and save it. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R082`.
- **FR-082**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083`.

## Success Criteria

- **SC-001**: Nineteen app skills and nineteen app ontology files exist. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004`.
- **SC-002**: The pack import reports no orphan class. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008`.
- **SC-004**: Every packaged ontology class reaches `bfo:Entity` through the core, and every agent prompt names only skills and tools its ontology links. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009`.
- **SC-003**: Two generator runs give identical bytes. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006`.
- **SC-011**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011`.
- **SC-012**: The surface check of the SDK finds no gap. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012`.
- **SC-013**: The prompt `anicraft-inspect_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014`.
- **SC-014**: The prompt `anicraft-render_frame` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015`.
- **SC-015**: The prompt `anicraft-run_command` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R016`.
- **SC-016**: The prompt `anicraft-run_script` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R017`.
- **SC-017**: The prompt `artcraft_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R018`.
- **SC-018**: The prompt `brand-designer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R019`.
- **SC-019**: The prompt `cadcraft-create_drawing` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R020`.
- **SC-020**: The prompt `cadcraft-query_drawing` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R021`.
- **SC-021**: The prompt `cadcraft-script_drawing` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R022`.
- **SC-022**: The prompt `craft-anything-gather_evidence` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R023`.
- **SC-023**: The prompt `craft-anything-open_investigation` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R024`.
- **SC-024**: The prompt `craft-anything-write_report` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R025`.
- **SC-025**: The prompt `craft-suite-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R026`.
- **SC-026**: The prompt `deckcraft-build_deck` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R027`.
- **SC-027**: The prompt `deckcraft-export_deck` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R028`.
- **SC-028**: The prompt `deckcraft-insert_content` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R029`.
- **SC-029**: The prompt `designcraft-inspect_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R030`.
- **SC-030**: The prompt `designcraft-lay_out_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R031`.
- **SC-031**: The prompt `designcraft-run_commands` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R032`.
- **SC-032**: The prompt `effectcraft-build_composition` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R033`.
- **SC-033**: The prompt `effectcraft-keyframe_property` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R034`.
- **SC-034**: The prompt `effectcraft-script_project` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R035`.
- **SC-035**: The prompt `figcraft-batch_edits` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R036`.
- **SC-036**: The prompt `figcraft-create_figure` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R037`.
- **SC-037**: The prompt `figcraft-edit_layers` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R038`.
- **SC-038**: The prompt `filmcraft-import_and_sequence` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R039`.
- **SC-039**: The prompt `filmcraft-inspect_project` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R040`.
- **SC-040**: The prompt `filmcraft-trim_sequence` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R041`.
- **SC-041**: The prompt `gridcraft-analyse_data` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R042`.
- **SC-042**: The prompt `gridcraft-edit_workbook` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R043`.
- **SC-043**: The prompt `gridcraft-run_commands` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R044`.
- **SC-044**: The prompt `lightcraft-develop_photo` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R045`.
- **SC-045**: The prompt `lightcraft-query_library` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R046`.
- **SC-046**: The prompt `lightcraft-run_commands` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R047`.
- **SC-047**: The prompt `mailcraft-open_mailbox` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R048`.
- **SC-048**: The prompt `mailcraft-read_messages` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R049`.
- **SC-049**: The prompt `mailcraft-save_mailbox` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R050`.
- **SC-050**: The prompt `mailcraft-send_message` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R051`.
- **SC-051**: The prompt `marketing-asset-producer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R052`.
- **SC-052**: The prompt `materialcraft-build_material` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R053`.
- **SC-053**: The prompt `materialcraft-export_material` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R054`.
- **SC-054**: The prompt `materialcraft-run_commands` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R055`.
- **SC-055**: The prompt `pdfcraft-add_bookmarks` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R056`.
- **SC-056**: The prompt `pdfcraft-edit_pdf` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R057`.
- **SC-057**: The prompt `pdfcraft-extract_content` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R058`.
- **SC-058**: The prompt `pdfcraft-fill_form` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R059`.
- **SC-059**: The prompt `pdfcraft-recognize_scans` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R060`.
- **SC-060**: The prompt `pdfcraft-redact_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R061`.
- **SC-061**: The prompt `photocraft-edit_image` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R062`.
- **SC-062**: The prompt `photocraft-export_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R063`.
- **SC-063**: The prompt `photocraft-inspect_session` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R064`.
- **SC-064**: The prompt `product-visualizer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R065`.
- **SC-065**: The prompt `promo-video-editor` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R066`.
- **SC-066**: The prompt `sales-collateral-producer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R067`.
- **SC-067**: The prompt `solidcraft-export_model` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R068`.
- **SC-068**: The prompt `solidcraft-model_body` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R069`.
- **SC-069**: The prompt `solidcraft-parameterize_design` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R070`.
- **SC-070**: The prompt `soundcraft-edit_session` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R071`.
- **SC-071**: The prompt `soundcraft-import_and_save` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R072`.
- **SC-072**: The prompt `soundcraft-mix_session` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R073`.
- **SC-073**: The prompt `texturecraft-export_textures` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R074`.
- **SC-074**: The prompt `texturecraft-paint_mesh` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R075`.
- **SC-075**: The prompt `texturecraft-run_commands` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R076`.
- **SC-076**: The prompt `vectorcraft-create_illustration` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R077`.
- **SC-077**: The prompt `vectorcraft-edit_selection` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R078`.
- **SC-078**: The prompt `vectorcraft-export_artwork` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R079`.
- **SC-079**: The prompt `wordcraft-format_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R080`.
- **SC-080**: The prompt `wordcraft-open_and_review` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R081`.
- **SC-081**: The prompt `wordcraft-write_document` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R082`.
- **SC-082**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083`.

## Assumptions

- The app command-line programs list their tools through `mcp`. Only a host with them runs `--refresh`.
- The engine rows `MEDULLA-TYPED-PACKS-R071.2`, `MEDULLA-TYPED-PACKS-R102.3` and `MEDULLA-TYPED-PACKS-R105` already cover how a pack ontology joins the core, so this spec adds no engine row.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). The upstream registry rows are in `CONN-CRAFT-SUITE-API-APPS`. Out of scope: engine ontology composition.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-009 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-009 | [test-spec.md](test-spec.md) |
| FR-010 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.1`, `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R010.2` | [plan.md](plan.md) | T-010 | [test-spec.md](test-spec.md) |
| FR-011 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-013 | [test-spec.md](test-spec.md) |
| FR-012 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R012` | [plan.md](plan.md) | T-014 | [test-spec.md](test-spec.md) |
| FR-013 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014` | [plan.md](plan.md) | T-015 | [test-spec.md](test-spec.md) |
| FR-014 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R015` | [plan.md](plan.md) | T-016 | [test-spec.md](test-spec.md) |
| FR-015 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R016` | [plan.md](plan.md) | T-017 | [test-spec.md](test-spec.md) |
| FR-016 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R017` | [plan.md](plan.md) | T-018 | [test-spec.md](test-spec.md) |
| FR-017 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R018` | [plan.md](plan.md) | T-019 | [test-spec.md](test-spec.md) |
| FR-018 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R019` | [plan.md](plan.md) | T-020 | [test-spec.md](test-spec.md) |
| FR-019 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R020` | [plan.md](plan.md) | T-021 | [test-spec.md](test-spec.md) |
| FR-020 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R021` | [plan.md](plan.md) | T-022 | [test-spec.md](test-spec.md) |
| FR-021 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R022` | [plan.md](plan.md) | T-023 | [test-spec.md](test-spec.md) |
| FR-022 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R023` | [plan.md](plan.md) | T-024 | [test-spec.md](test-spec.md) |
| FR-023 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R024` | [plan.md](plan.md) | T-025 | [test-spec.md](test-spec.md) |
| FR-024 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R025` | [plan.md](plan.md) | T-026 | [test-spec.md](test-spec.md) |
| FR-025 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R026` | [plan.md](plan.md) | T-027 | [test-spec.md](test-spec.md) |
| FR-026 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R027` | [plan.md](plan.md) | T-028 | [test-spec.md](test-spec.md) |
| FR-027 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R028` | [plan.md](plan.md) | T-029 | [test-spec.md](test-spec.md) |
| FR-028 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R029` | [plan.md](plan.md) | T-030 | [test-spec.md](test-spec.md) |
| FR-029 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R030` | [plan.md](plan.md) | T-031 | [test-spec.md](test-spec.md) |
| FR-030 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R031` | [plan.md](plan.md) | T-032 | [test-spec.md](test-spec.md) |
| FR-031 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R032` | [plan.md](plan.md) | T-033 | [test-spec.md](test-spec.md) |
| FR-032 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R033` | [plan.md](plan.md) | T-034 | [test-spec.md](test-spec.md) |
| FR-033 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R034` | [plan.md](plan.md) | T-035 | [test-spec.md](test-spec.md) |
| FR-034 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R035` | [plan.md](plan.md) | T-036 | [test-spec.md](test-spec.md) |
| FR-035 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R036` | [plan.md](plan.md) | T-037 | [test-spec.md](test-spec.md) |
| FR-036 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R037` | [plan.md](plan.md) | T-038 | [test-spec.md](test-spec.md) |
| FR-037 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R038` | [plan.md](plan.md) | T-039 | [test-spec.md](test-spec.md) |
| FR-038 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R039` | [plan.md](plan.md) | T-040 | [test-spec.md](test-spec.md) |
| FR-039 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R040` | [plan.md](plan.md) | T-041 | [test-spec.md](test-spec.md) |
| FR-040 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R041` | [plan.md](plan.md) | T-042 | [test-spec.md](test-spec.md) |
| FR-041 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R042` | [plan.md](plan.md) | T-043 | [test-spec.md](test-spec.md) |
| FR-042 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R043` | [plan.md](plan.md) | T-044 | [test-spec.md](test-spec.md) |
| FR-043 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R044` | [plan.md](plan.md) | T-045 | [test-spec.md](test-spec.md) |
| FR-044 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R045` | [plan.md](plan.md) | T-046 | [test-spec.md](test-spec.md) |
| FR-045 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R046` | [plan.md](plan.md) | T-047 | [test-spec.md](test-spec.md) |
| FR-046 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R047` | [plan.md](plan.md) | T-048 | [test-spec.md](test-spec.md) |
| FR-047 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R048` | [plan.md](plan.md) | T-049 | [test-spec.md](test-spec.md) |
| FR-048 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R049` | [plan.md](plan.md) | T-050 | [test-spec.md](test-spec.md) |
| FR-049 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R050` | [plan.md](plan.md) | T-051 | [test-spec.md](test-spec.md) |
| FR-050 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R051` | [plan.md](plan.md) | T-052 | [test-spec.md](test-spec.md) |
| FR-051 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R052` | [plan.md](plan.md) | T-053 | [test-spec.md](test-spec.md) |
| FR-052 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R053` | [plan.md](plan.md) | T-054 | [test-spec.md](test-spec.md) |
| FR-053 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R054` | [plan.md](plan.md) | T-055 | [test-spec.md](test-spec.md) |
| FR-054 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R055` | [plan.md](plan.md) | T-056 | [test-spec.md](test-spec.md) |
| FR-055 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R056` | [plan.md](plan.md) | T-057 | [test-spec.md](test-spec.md) |
| FR-056 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R057` | [plan.md](plan.md) | T-058 | [test-spec.md](test-spec.md) |
| FR-057 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R058` | [plan.md](plan.md) | T-059 | [test-spec.md](test-spec.md) |
| FR-058 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R059` | [plan.md](plan.md) | T-060 | [test-spec.md](test-spec.md) |
| FR-059 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R060` | [plan.md](plan.md) | T-061 | [test-spec.md](test-spec.md) |
| FR-060 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R061` | [plan.md](plan.md) | T-062 | [test-spec.md](test-spec.md) |
| FR-061 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R062` | [plan.md](plan.md) | T-063 | [test-spec.md](test-spec.md) |
| FR-062 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R063` | [plan.md](plan.md) | T-064 | [test-spec.md](test-spec.md) |
| FR-063 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R064` | [plan.md](plan.md) | T-065 | [test-spec.md](test-spec.md) |
| FR-064 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R065` | [plan.md](plan.md) | T-066 | [test-spec.md](test-spec.md) |
| FR-065 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R066` | [plan.md](plan.md) | T-067 | [test-spec.md](test-spec.md) |
| FR-066 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R067` | [plan.md](plan.md) | T-068 | [test-spec.md](test-spec.md) |
| FR-067 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R068` | [plan.md](plan.md) | T-069 | [test-spec.md](test-spec.md) |
| FR-068 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R069` | [plan.md](plan.md) | T-070 | [test-spec.md](test-spec.md) |
| FR-069 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R070` | [plan.md](plan.md) | T-071 | [test-spec.md](test-spec.md) |
| FR-070 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R071` | [plan.md](plan.md) | T-072 | [test-spec.md](test-spec.md) |
| FR-071 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R072` | [plan.md](plan.md) | T-073 | [test-spec.md](test-spec.md) |
| FR-072 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R073` | [plan.md](plan.md) | T-074 | [test-spec.md](test-spec.md) |
| FR-073 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R074` | [plan.md](plan.md) | T-075 | [test-spec.md](test-spec.md) |
| FR-074 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R075` | [plan.md](plan.md) | T-076 | [test-spec.md](test-spec.md) |
| FR-075 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R076` | [plan.md](plan.md) | T-077 | [test-spec.md](test-spec.md) |
| FR-076 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R077` | [plan.md](plan.md) | T-078 | [test-spec.md](test-spec.md) |
| FR-077 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R078` | [plan.md](plan.md) | T-079 | [test-spec.md](test-spec.md) |
| FR-078 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R079` | [plan.md](plan.md) | T-080 | [test-spec.md](test-spec.md) |
| FR-079 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R080` | [plan.md](plan.md) | T-081 | [test-spec.md](test-spec.md) |
| FR-080 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R081` | [plan.md](plan.md) | T-082 | [test-spec.md](test-spec.md) |
| FR-081 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R082` | [plan.md](plan.md) | T-083 | [test-spec.md](test-spec.md) |
| FR-082 | `CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R083` | plan.md Production caller chain | T-084 | tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names |
