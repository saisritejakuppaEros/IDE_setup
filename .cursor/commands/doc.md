### **Task: Prepare Documentation for the Codebase**

1. **Check for a folder named `docs/`.**

   * If it **does not exist**, create the folder.

2. **If `docs/` already exists:**

   * Use `git diff` (staged or against the target branch) to detect newly added modules, files, or significant changes.
   * For each new or changed module, create a **new documentation file** inside `docs/`.

3. **Each documentation file should include:**

   * **Module Name**
   * **Purpose / What it is used for** (simple explanation, no technical deep dive)
   * **Inputs** (what data or parameters it receives)
   * **Outputs** (what it returns or produces)
   * **Basic structure** (short, high-level overview of functions/classes)

4. **Do not include technical implementation details.**
   Keep the document simple, descriptive, and easy to understand.