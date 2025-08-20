class Comparer:
    def compare_sheets(self, sheet1_path, sheet2_path):
        import pandas as pd
        
        # Read the Excel sheets
        sheet1 = pd.read_excel(sheet1_path)
        sheet2 = pd.read_excel(sheet2_path)
        
        # Find differences
        differences = []
        
        # Compare the two sheets
        for column in sheet1.columns:
            if column in sheet2.columns:
                diff = sheet1[column].compare(sheet2[column])
                if not diff.empty:
                    differences.append({column: diff})
            else:
                differences.append({column: "Column not found in second sheet"})
        
        for column in sheet2.columns:
            if column not in sheet1.columns:
                differences.append({column: "Column not found in first sheet"})
        
        return differences