import streamlit as st
import pandas as pd
from merger import Merger
from comparer import Comparer

def main():
    st.title("Excel Merger and Comparer")
    
    st.header("Upload Excel Sheets")
    sheet1 = st.file_uploader("Choose the first Excel sheet", type=["xlsx"])
    sheet2 = st.file_uploader("Choose the second Excel sheet", type=["xlsx"])
    if sheet1 is None or sheet2 is None:
        st.info("Por favor, carregue as duas planilhas Excel para continuar.")
        return
    if st.button("Merge Sheets"):
        if sheet1 is not None and sheet2 is not None:
            merger = Merger()
            merged_data = merger.merge_sheets(sheet1, sheet2)
            st.success("Sheets merged successfully!")
            st.write(merged_data)
            merged_df = pd.DataFrame(merged_data)
            st.download_button("Download Merged Data", merged_df.to_csv(index=False).encode('utf-8'), "merged_output.csv", "text/csv")
        else:
            st.error("Please upload both Excel sheets.")
    
    if st.button("Compare Sheets"):
        if sheet1 is not None and sheet2 is not None:
            comparer = Comparer()
            differences = comparer.compare_sheets(sheet1, sheet2)
            if differences:
                st.warning("Differences found between the sheets:")
                for diff in differences:
                    st.write(diff)
            else:
                st.success("No differences found between the sheets.")
        else:
            st.error("Please upload both Excel sheets.")

if __name__ == "__main__":
    main()