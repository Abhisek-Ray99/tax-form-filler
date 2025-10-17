import fitz  # PyMuPDF
import json
from jsonpath_ng import parse

class TaxForm:
    """
    Fills a pre-existing, fillable PDF tax form using a specification
    that maps data paths to PDF field names.
    This class uses PyMuPDF (fitz) for robust field updating.
    """
    def __init__(self, spec_path: str):
        """Loads and parses the form specification JSON."""
        with open(spec_path, 'r') as f:
            self.spec = json.load(f)

    def _find_widget_by_name(self, page, name: str):
        """Helper to find a widget (form field) on a page by its name."""
        for widget in page.widgets():
            if widget.field_name == name:
                return widget
        return None

    def fill_form(self, data_path: str, output_path: str, base_pdf_path: str):
        """
        Fills the tax form with data and saves it to a new PDF.

        Args:
            data_path (str): Path to the JSON data file.
            output_path (str): Path to save the filled PDF.
            base_pdf_path (str): Path to the blank, fillable PDF template.
        """
        # Load the data that will be used to fill the form
        with open(data_path, 'r') as f:
            data = json.load(f)

        # Open the base fillable PDF
        doc = fitz.open(base_pdf_path)

        # Iterate through each page defined in our specification
        for page_spec in self.spec['pages']:
            page_num = page_spec['page_number']
            if page_num > len(doc):
                print(f"Warning: Spec defines page {page_num}, but PDF only has {len(doc)} pages.")
                continue

            page = doc[page_num - 1]

            # Iterate through each field mapping in our specification
            for field_spec in page_spec['fields']:
                field_id = field_spec['id']
                data_path = field_spec['data_path']

                # Find the widget in the PDF that matches our spec's field ID
                widget = self._find_widget_by_name(page, field_id)
                if not widget:
                    # This is not an error, as some fields might be optional
                    # print(f"Warning: Field '{field_id}' not found on page {page_num} of the PDF.")
                    continue

                # Use jsonpath to get the value from our data file
                jsonpath_expression = parse(data_path)
                match = jsonpath_expression.find(data)
                value = match[0].value if match else None

                if value is None:
                    continue # Skip if no data is provided for this field

                # Update widget value based on its type
                # For Checkboxes, the PDF expects "Yes" or "Off" as values.
                if widget.field_type_string == "CheckBox":
                    widget.field_value = "Yes" if bool(value) else "Off"
                # For RadioButtons, the value we set must match one of the available choices
                elif widget.field_type_string == "RadioButton":
                    # The `value` from data must match the export value of one of the buttons in the group
                     widget.field_value = str(value)
                else: # Text, ComboBox, etc.
                    widget.field_value = str(value)
                
                # Apply the change to the widget
                widget.update()
        
        # Save the updated PDF with garbage collection and compression for smaller file size
        doc.save(output_path, garbage=4, deflate=True)
        doc.close()
        
        print(f"Successfully created filled form at: {output_path}")