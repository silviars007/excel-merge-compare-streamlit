# Excel Merge and Compare Streamlit Application

This project provides a user-friendly interface to merge and compare two Excel sheets using Streamlit. Users can upload their Excel files, and the application will display the merged data as well as any differences found between the two sheets.

## Project Structure

```
excel-merge-compare-streamlit
├── src
│   ├── app.py          # Main entry point for the Streamlit application
│   ├── merger.py       # Contains the Merger class for merging sheets
│   ├── comparer.py     # Contains the Comparer class for comparing sheets
│   └── utils.py        # Utility functions for file handling and data processing
├── requirements.txt     # Lists the dependencies required for the project
└── README.md            # Documentation for the project
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd excel-merge-compare-streamlit
   ```

2. **Install the required dependencies:**
   It is recommended to use a virtual environment. You can create one using:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
   Then install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the Streamlit application:**
   ```bash
   streamlit run src/app.py
   ```

2. **Upload your Excel files:**
   - Use the provided interface to upload the two Excel sheets you want to merge and compare.

3. **View the results:**
   - The application will display the merged data and any differences found between the two sheets.

## Dependencies

- Streamlit
- pandas

## Contributing

Feel free to submit issues or pull requests if you have suggestions or improvements for the project.