from langchain_core.documents import Document
from pypdf import PdfReader


def load_pages(path:str) -> list[Document]:
    reader = PdfReader(path)
    labels = reader.page_labels
    created = reader.metadata.creation_date.isoformat()
    documents = []
    for idx, page in enumerate(reader.pages):
        extracted_page = page.extract_text()
        meta ={
                "source": path,
                "page": idx,
                "page_label": labels[idx],
                "creationdate": created
            }
        document = Document(page_content=extracted_page, metadata=meta)
        documents.append(document)
    return documents

if __name__ == "__main__":
    check_page = load_pages("data/icici-healthbooster.pdf")
    print(len(check_page), check_page[0])