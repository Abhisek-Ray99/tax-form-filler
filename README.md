# 🧾 Automated PDF Tax Form Filler

This project provides a **robust, specification-driven system** for automatically filling **U.S. tax forms** like the **IRS 1040**, **W-2**, and **1099-MISC**.  
It leverages **Python** and the powerful **PyMuPDF (`fitz`)** library to read and update existing fillable PDF forms with precision and consistency.

---

## 🚀 Core Concept & Architecture

The system is designed around a **clean separation of concerns**, allowing flexibility and reusability.

### 🧩 Architecture Overview

1. **The PDF Template**  
   A standard, *fillable PDF form* (downloaded from [irs.gov](https://www.irs.gov/)).  
   This file defines all field positions, fonts, and field IDs.

2. **The Specification (Spec) File**  
   A simple JSON file that acts as a **mapping layer** — linking data fields to their corresponding PDF field IDs.

3. **The Data File**  
   A JSON file containing the actual taxpayer or business data to be populated in the form.

4. **The Python Engine**  
   Reads the spec, locates fields in the PDF, retrieves data, and fills the form automatically.

---

## 📁 Project Structure

- `annotations/`: # Auto-generated spec templates
- `data/`: Contains sample JSON data files for each tax form.
- `output/`: The destination for the generated, filled-out PDF forms.
- `src/`: Contains the core Python source code.
- `specs/`: Contains the JSON specifications that define the layout and data bindings for each tax form.
- `templates/`: Contains the blank PDF tax form templates.


**Add PDF Templates:**
    Place the PDF form templates for each form into the `templates/` directory.

## How to Run

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2. **Run the inspector utility to extract all internal field names from your template.**
    ```bash
    python src/utility_inspect_pdf.py <path_to_pdf_file>
    ```
    This will generate a JSON file in the `annotations/` directory, which you can use as a reference for the spec file.

3. **Create a spec file for your form.**
    Copy the `annotations/form1040_spec.json` file and rename it to `form1040_spec.json`.  
    Edit the file to match your form's internal field names and data paths.

    Before (Auto-Generated):

    ```json
    {
    "id": "topmostSubform[0].Page1[0].f1_04[0]",
    "type": "Text",
    "data_path": "$.path.to.f1_04"
    }
    ```

        After (Customized):

    ```json
    {
    "id": "topmostSubform[0].Page1[0].f1_04[0]",
    "data_path": "$.taxpayer.first_name"
    }
    ```

4. **Create the Data File**
```json
{
  "taxpayer": {
    "first_name": "JOHN M",
    "last_name": "DOE",
    "ssn": "987-65-4321",
    "address": {
      "street": "123 Main Street, Apt 4B",
      "city": "ANYTOWN",
      "state": "CA",
      "zip": "12345"
    }
  },
  "filing_status_single": true
}
```

5. **Run the Application:**
    Open src/main.py and update the forms_to_process list:
    ```python
    forms_to_process = [
        {
            "name": "Form 1040",
            "spec": "specs/form1040_spec.json",
            "data": "data/sample_1040_data.json",
            "template": "templates/f1040--2024.pdf",
            "output": os.path.join(output_dir, "filled_form_1040.pdf")
        },
        ...
    ]
    ```

6.  **Run the Application:**
    Execute the main script from the project's root directory:
    ```bash
    python src/main.py
    ```
    The script will process all defined forms and place the output in the `output/` directory.