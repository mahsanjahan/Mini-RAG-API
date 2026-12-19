from io import BytesIO
from pypdf import PdfReader

#اسختراج متن از pdf بصورت bytes
def extract_text_from_pdf(file_bytes:bytes) -> str:
    reader = PdfReader(BytesIO(file_bytes))
    pages_text = []
    for page in reader.pages:
        text = page.extract_text() or "" 
        pages_text.append(text)
    return "\n".join(pages_text)

def extract_text_from_text(file_bytes : bytes) ->str:
    return file_bytes.decode("utf-8" , errors="ignore")

def extract_text(file_bytes : bytes , file_name : str) -> str:
    name = file_name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    if name.endswith(".txt"):
        return extract_text_from_text(file_bytes)
    raise ValueError("فقط فایل های txt و pdf پشتیبانی میشوند.")

def chunk_text(text : str , chunk_size : int = 500 , overlap : int = 50) ->list[str]:
    text = text.strip()
    if not text:
        return []
    chunks = []
    start = 0
    text_len = len(text)

    #چانک بندی کردن
    while start < text_len:
        end = min(start + chunk_size , text_len)
        #اگر وسط کلمه بود از مرز کلمه ببره
        if end < text_len :
            last_space = text.rfind(" ",start , end)
            if last_space > start + chunk_size // 2:
                end = last_space

        chunk = text[start:end].strip()
        if chunk :
            chunks.append(chunk)

        #اگه به انتهای متن رسید تموم
        if end >= text_len:
            break

        #شروع تکه بعد با همپوشانی
        new_start = end - overlap
        if new_start <= start:
            new_start = end 
        start = new_start

    return chunks

