# Import libraries
import seaborn as sns
import pandas as pd

### Import data from this URL - download the file and save it as energy_data.xlsx
url = "https://www.energyinst.org/__data/assets/excel_doc/0007/1055545/EI-stats-review-all-data.xlsx"

file = "energy_data.xlsx"

# Load the excel file
xls = pd.ExcelFile(file)

# List all sheets in the excel file
print(xls.sheet_names)
