from pypdf import PdfReader

reader = PdfReader("data/icici-healthbooster.pdf")
extracted_pages = []

for idx, page in enumerate(reader.pages):
    extracted_page = page.extract_text()
    extracted_pages.append(
        {
            "page": idx,
            "text": extracted_page      
        }
    )


if __name__ == "__main__":
    print(len(extracted_pages))