**Description**  
As a sales‑support employee  
I want a desktop application that records all communications with each client in structured JSON files and provides visual tools for viewing, merging, backing up, and tracking commitments  
So that I can maintain a complete, searchable history of client interactions across the team without access restrictions  

**Acceptance Criteria**  

- The application runs on Windows (or cross‑platform) with a graphical user interface.  
- Users can select a folder where all client JSON files are stored; the path is saved for future sessions.  
- For each client a separate JSON file is created automatically when the first entry is added.  
- UI allows adding a new communication record that includes:  
  - Date and time of interaction  
  - Employee name (selected from a configurable list)  
  - Client request description  
  - Employee response text  
  - Optional topic label(s) for categorising the discussion  
- Records can be edited or deleted by the employee who created them.  
- UI shows a chronological history view of all records for the selected client, grouped by topic if defined.  
- Users can mark a record as a **commitment** by adding:  
  - Commitment description  
  - Expected delivery date  
  The record receives a distinct “commitment” flag in the JSON structure.  
- On loading any client file(s), the application scans for commitments whose expected delivery date is less than 30 days away and displays a non‑intrusive notification list on a dedicated screen.  
- A separate screen lists all commitments for the currently selected client, sortable by due date or creation date.  
- The application provides an **Import / Merge** button:  
  - Users select one or more JSON files belonging to the same client (from different employees).  
  - The app merges their communication arrays, preserving chronological order and eliminating duplicate entries (same timestamp, employee, and request text).  
  - Merged result is saved back to the selected client’s master file.  
- A **Backup** button creates a zip archive of the entire chosen storage folder with timestamped filename in a user‑specified backup location.  
- A **Restore** function allows selecting a previously created backup archive and restores the original JSON files to the storage folder, overwriting existing files after user confirmation.  
- All file I/O operations handle read/write errors gracefully and show clear error messages without crashing.  
- The JSON schema for each client file includes:  
  - `clientId` (string)  
  - `clientName` (string)  
  - `communications` (array of objects with fields: `timestamp`, `employee`, `request`, `response`, `topics[]`, optional `commitment` object containing `description` and `dueDate`)  
- The application does not enforce any user authentication or network permissions; files are plain JSON accessible to all team members.  
- Documentation includes a short user guide describing folder setup, file creation, merging, backup/restore, and commitment notification handling.