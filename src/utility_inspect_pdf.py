import fitz
import sys
import json
import os

def inspect_and_generate_spec(pdf_path):
    """
    Opens a PDF, prints a detailed list of its interactive form fields,
    and saves this information as a structured JSON specification file.
    """
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF file: {e}")
        return

    print(f"\n--- Field Inspection Report for: {pdf_path} ---")

    # Prepare the JSON structure
    spec_data = {
        "pdf_info": {
            "source_file": os.path.basename(pdf_path)
        },
        "pages": []
    }
    
    total_fields = 0
    has_form_fields = False
    
    for page_num, page in enumerate(doc):
        widgets = list(page.widgets()) # Get a list of widgets
        if not widgets:
            continue
            
        has_form_fields = True
        print(f"\n[ Page {page_num + 1} ]")
        
        page_spec = {
            "page_number": page_num + 1,
            "fields": []
        }

        for widget in widgets:
            total_fields += 1
            field_name = widget.field_name
            
            # Print to console for immediate feedback
            print(f"  - ID (field_name): '{field_name}'")
            print(f"    Type: {widget.field_type_string}")
            print(f"    Value: '{widget.field_value}'")
            print(f"    Rect: {widget.rect}")

            # Create the JSON object for this field
            field_entry = {
                "id": field_name,
                "type": widget.field_type_string,
                "data_path": f"$.path.to.{field_name.split('.')[-1].strip('[]0123456789')}" # A helpful default
            }
            page_spec["fields"].append(field_entry)
            
        spec_data["pages"].append(page_spec)

    doc.close()

    if has_form_fields:
        print(f"\n--- End of Report: Found {total_fields} total fields. ---")
        
        # --- JSON File Generation ---
        # Create the output directory if it doesn't exist
        output_dir = "annotations"
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate the output filename
        base_filename = os.path.splitext(os.path.basename(pdf_path))[0]
        json_filename = f"{base_filename}_spec.json"
        json_filepath = os.path.join(output_dir, json_filename)
        
        # Save the JSON file
        try:
            with open(json_filepath, 'w') as f:
                json.dump(spec_data, f, indent=2)
            print(f"\n✅ Successfully generated annotation spec at: {json_filepath}")
        except Exception as e:
            print(f"\n❌ Error saving JSON file: {e}")

    else:
        print("\n--- This PDF does not contain any interactive form fields. ---")
        
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python utility_inspect_pdf.py <path_to_pdf_file>")
    else:
        inspect_and_generate_spec(sys.argv[1])