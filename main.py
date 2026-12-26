import tkinter as tk
from tkinter import filedialog
from PyPDF2 import PdfWriter


def merge_pdfs(pdf_list, output_filename="merged-pdf.pdf"):
    merger = PdfWriter()
    for pdf in pdf_list:
        merger.append(pdf)
    merger.write(output_filename)
    merger.close()
    print(f"Success! Merged {len(pdf_list)} files into '{output_filename}'.")


if __name__ == "__main__":
    # Hide the blank main tkinter window
    root = tk.Tk()
    root.withdraw()

    print("Select the PDF files you want to merge...")
    # Opens a Windows file browser (hold Ctrl to select multiple files)
    pdfs = filedialog.askopenfilenames(
        title="Select PDFs to Merge", filetypes=[("PDF Files", "*.pdf")]
    )

    if pdfs:
        merge_pdfs(pdfs)
    else:
        print("No files selected.")
