from pypdf import PdfReader

reader = PdfReader("data/icici-healthbooster.pdf")
page_number=0
page = reader.pages[page_number]
extracted_text = page.extract_text()


if __name__ == "__main__":
    print(extracted_text)