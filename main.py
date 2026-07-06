import os
from reader import read_pdf, read_word
from speaker import speak_summary

folder_path = "./my_documents"

def start_project():
    for filename in os.listdir(folder_path):
        if not (filename.endswith(".pdf") or filename.endswith(".docx")):
            continue

        text = ""
        file_path = os.path.join(folder_path, filename)
        
        if filename.endswith(".pdf"):
            text = read_pdf(file_path)
        elif filename.endswith(".docx"):
            text = read_word(file_path)
            
        if text and text.strip():
            full_text = " ".join(text.split())
            print(f"Read content from {filename}: {full_text}")
            message = f"Important file found: {filename}"
            print(message)
            speak_summary(full_text)
            speak_summary(message)
        else:
            print(f"Fail to read content from {filename}")

if __name__ == "__main__":
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    start_project()