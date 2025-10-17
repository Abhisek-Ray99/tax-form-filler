import os
from form_filler import TaxForm

def run():
    """
    Main function to execute the filling process for a list of tax forms.
    This script serves as the entry point for the application.
    """
    # Ensure the output directory exists
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # A list of dictionaries, each defining a complete form-filling job.
    # To add a new form, just add another dictionary to this list.
    forms_to_process = [
        {
            "name": "Form 1040",
            "spec": "specs/form1040_spec.json",
            "data": "data/sample_1040_data.json",
            "template": "templates/f1040--2024.pdf",
            "output": os.path.join(output_dir, "filled_form_1040.pdf")
        },
        {
            "name": "Form W-2",
            "spec": "specs/formW2_spec.json",
            "data": "data/sample_w2_data.json",
            "template": "templates/fw2--2025.pdf",
            "output": os.path.join(output_dir, "filled_form_W2.pdf")
        },
        {
            "name": "Form 1099-MISC",
            "spec": "specs/form1099misc_spec.json",
            "data": "data/sample_1099misc_data.json",
            "template": "templates/f1099msc--2025.pdf",
            "output": os.path.join(output_dir, "filled_form_1099_MISC.pdf")
        }
    ]

    # Iterate through the list and process each form job
    for form_config in forms_to_process:
        print(f"--- Processing {form_config['name']} ---")
        try:
            # Check if the required template file exists before attempting to process
            if not os.path.exists(form_config['template']):
                print(f"ERROR: Template file not found at '{form_config['template']}'. Skipping this form.")
                continue

            # Instantiate the TaxForm object with its corresponding specification
            tax_form = TaxForm(spec_path=form_config['spec'])

            # Call the fill_form method with the paths defined in the config
            tax_form.fill_form(
                data_path=form_config['data'],
                base_pdf_path=form_config['template'],
                output_path=form_config['output']
            )

        except FileNotFoundError as e:
            print(f"ERROR: A required file was not found for '{form_config['name']}': {e}")
        except Exception as e:
            print(f"An unexpected error occurred while processing '{form_config['name']}': {e}")
        finally:
            print("-" * (len(form_config['name']) + 22))
            print() # Add a blank line for better readability


if __name__ == '__main__':
    run()