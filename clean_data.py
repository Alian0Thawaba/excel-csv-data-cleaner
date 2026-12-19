import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

INPUT_FILE = "raw_sales_data.csv"
OUTPUT_FILE = "cleaned_sales_report.xlsx"

def clean_sales_data():
    df = pd.read_csv(INPUT_FILE)
    initial_rows = len(df)

    # 1. إزالة المسافات الزائدة من جميع الأعمدة النصية
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
        df.loc[df[col].isin(["", "nan", "None"]), col] = pd.NA

    # 2. إزالة الصفوف المكررة
    df = df.drop_duplicates()
    duplicates_removed = initial_rows - len(df)

    # 3. توحيد حالة الأحرف (Title Case)
    for col in ["Customer_Name", "Product", "Category", "Region"]:
        df[col] = df[col].str.title()

    # 4. تعبئة المناطق المفقودة وتنظيف الأسعار والكميات
    df["Region"] = df["Region"].fillna("Unknown")
    df["Unit_Price"] = (
        df["Unit_Price"]
        .astype(str)
        .str.replace(r"[$,\s]", "", regex=True)
    )
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

    # 5. حذف الصفوف التي تفتقد بيانات أساسية (العميل أو الكمية أو السعر)
    df = df.dropna(subset=["Customer_Name", "Quantity", "Unit_Price"]).copy()
    df["Quantity"] = df["Quantity"].astype(int)

    # 6. توحيد صيغة التواريخ
    try:
        df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed", errors="coerce")
    except ValueError:
        df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    df = df.dropna(subset=["Order_Date"])
    df["Order_Date"] = df["Order_Date"].dt.strftime("%Y-%m-%d")

    # 7. حساب إجمالي الإيراد وترتيب الجدول
    df["Total_Revenue"] = df["Quantity"] * df["Unit_Price"]
    df = df.sort_values(by="Order_Date").reset_index(drop=True)

    # 8. إنشاء جدول ملخص حسب الفئة (Category Summary)
    summary_df = (
        df.groupby("Category", as_index=False)
        .agg(
            Total_Orders=("Order_ID", "count"),
            Total_Units=("Quantity", "sum"),
            Total_Revenue=("Total_Revenue", "sum"),
        )
        .sort_values(by="Total_Revenue", ascending=False)
    )

    # 9. التصدير إلى Excel مع التنسيق الاحترافي
    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned_Sales", index=False)
        summary_df.to_excel(writer, sheet_name="Category_Summary", index=False)

        header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True)

        for sheet_name in ["Cleaned_Sales", "Category_Summary"]:
            ws = writer.sheets[sheet_name]
            ws.freeze_panes = "A2"

            # تنسيق صف العناوين
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center", vertical="center")

            # تنسيق العملة وضبط عرض الأعمدة تلقائياً
            for col_idx, col_cells in enumerate(ws.columns, start=1):
                col_header = str(col_cells[0].value)
                max_len = max(len(str(c.value or "")) for c in col_cells)
                ws.column_dimensions[get_column_letter(col_idx)].width = max_len + 4

                if col_header in ["Unit_Price", "Total_Revenue"]:
                    for cell in col_cells[1:]:
                        cell.number_format = "$#,##0.00"

    print(f"Cleaning complete! Saved to: {OUTPUT_FILE}")
    print(f"- Initial rows: {initial_rows}")
    print(f"- Duplicates removed: {duplicates_removed}")
    print(f"- Clean rows exported: {len(df)}")
    print(f"- Total Revenue: ${df['Total_Revenue'].sum():,.2f}")

if __name__ == "__main__":
    clean_sales_data()
