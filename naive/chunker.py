from naive.extractor import extracted_pages
chunks = []
idx = 0

for page in extracted_pages:
    content = page['text']
    page_number = page['page']

    for i in range(0, len(content), 450): 
        chunk = content[i:i+500]
        chunks.append({
            "id": idx,
            "text": chunk,
            "page": page_number
        })
        idx += 1

if __name__ == "__main__":
    print (len(chunks))