# Project Report: Automatic File Organizer (CLI)
**Domain:** Python Development Internship  
**Task:** File Organizer  

---

## 1. Objective
The primary objective of this application is to build an automated file management utility using Python to sort and organize messy directories. By scanning files in a specified directory and classifying them according to their file extensions, the script groups files into designated categories, saving manual effort and cleaning clutter efficiently.

## 2. Requirements Implemented
The application handles directory organization dynamically through the following design rules:
* **Target Categorization:** Maps common file formats into clean target subfolders:
  * **Images:** `.jpg`, `.jpeg`, `.png`, `.gif`
  * **Docs:** `.pdf`, `.doc`, `.docx`, `.txt`
  * **Videos:** `.mp4`, `.mkv`, `.avi`
* **Dynamic Directory Creation:** Automatically scans for and builds these target folders using failsafe conditions if they do not exist yet.
* **Catch-All Fallback ("Others"):** Directs any file with an unmapped extension safely into a fallback directory labeled `Others`, ensuring no files are left scattered or omitted.
* **Directory Skipping Safety:** Evaluates file types to ensure the script skips processing subdirectories, preventing recursive loop conflicts.

## 3. Key Features & Technical Methodology
* **Robust File System Interaction:** Integrates Python's built-in `os` module to scan directory trees (`os.listdir`) and evaluate path configurations safely across different operating systems.
* **Extension Extraction:** Implements `os.path.splitext` to separate file names from their extensions cleanly, normalizing the string output to lowercase to eliminate case-sensitive mismatches.
* **Active File Relocation:** Leverages the `shutil.move` method to carry out absolute file streaming transfer from the root source path to the sorted destination directories.
* **Real-Time Execution Logging:** Employs explicit console print statements for each successful file transfer step, giving users full visibility into the organization workflow as it happens.

## 4. System Output
The script processes the target directory instantly upon execution. It prints clear, itemized tracking logs for every single transfer action (e.g., `image.png moved to Images`) and terminates with a definitive summary alert message: `File organization completed!`.

## 5. Conclusion
The Automatic File Organizer project successfully accomplishes its file system management goals. It serves as a practical demonstration of handling advanced Python system libraries (`os` and `shutil`), dictionary structures for multi-extension grouping, flags for conditional logic tracking, loops, and terminal activity tracing.
