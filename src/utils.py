def read_excel(file_path):
    return pd.read_excel(file_path)

def save_to_excel(data, output_path):
    data.to_excel(output_path, index=False)

def validate_file_extension(file_path):
    if not file_path.endswith(('.xlsx', '.xls')):
        raise ValueError("File must be an Excel file with .xlsx or .xls extension.")