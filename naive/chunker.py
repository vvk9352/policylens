from naive.extractor import extracted_text, page_number

chunks = []
idx = 0
for i in range(0, len(extracted_text), 450):
    chunk = extracted_text[i:i+500]
    chunks.append({
        "id": idx,
        "text": chunk,
        "page": page_number
    })
    idx += 1

if __name__ == "__main__":
    print(chunks)