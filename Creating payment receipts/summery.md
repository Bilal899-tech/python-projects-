# Payment Receipt Generator

This project allows you to generate professional PDF payment receipts using Python and the `reportlab` library.

## How to Start

### 1. Prerequisites
- Python 3.x installed on your system.
- A virtual environment is recommended (already set up in `.venv`).

### 2. Installation
Install the required `reportlab` library using pip:
```bash
pip install reportlab
```
Or if you are using the specific virtual environment in this project:
```powershell
& ".venv/Scripts/python.exe" -m pip install reportlab
```

### 3. Running the Generator
To generate a receipt, run the `receipt_generator.py` script:
```bash
python receipt_generator.py
```
Or using the virtual environment:
```powershell
& ".venv/Scripts/python.exe" receipt_generator.py
```

## Project Structure
- `receipt_generator.py`: The main script that contains the logic for creating the PDF.
- `receipt.pdf`: The generated output file (created after running the script).
- `.venv/`: The virtual environment containing dependencies.

## How to Customize
You can customize the receipt by modifying the `sample_data` dictionary in `receipt_generator.py`:

```python
sample_data = {
    "receipt_number": "YOUR-NUMBER",
    "date": "DD/MM/YYYY",
    "customer_name": "Customer Name",
    "items": [
        {
            "date": "Item Date",
            "description": "Item Description",
            "duration": "Duration/Quantity",
            "amount": "Price/-"
        }
    ],
    "subtotal": "Subtotal/-",
    "discount": "-Discount/-",
    "total": "Total/-"
}
```

## Features
- **Professional Layout**: Includes header, customer details, and a styled table.
- **Auto-Styling**: Alternating row colors for better readability.
- **Flexible Data**: Easy to add or remove items from the receipt.
