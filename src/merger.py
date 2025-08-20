class Merger:
    def merge_sheets(self, sheet1_path, sheet2_path):
        import pandas as pd
        
        # Read the Excel files
        sheet1 = pd.read_excel(sheet1_path)
        sheet2 = pd.read_excel(sheet2_path)
        
        # Merge the sheets
        merged_data = pd.concat([sheet1, sheet2], ignore_index=True)
        
        # Save the merged data to a new Excel file
        merged_data.to_excel('merged_output.xlsx', index=False)
        
        return merged_data