import pyttsx3
from pypdf import PdfReader

filename = r"C:\Users\anurag\Downloads\Python Programming.pdf"

reader = PdfReader(filename)

# total pages
print("Total pages:", len(reader.pages))

page_number = 7  # choose the page you want

page = reader.pages[page_number]

text = page.extract_text()
if not text:
    text = "No readable text found on this page."

speaker = pyttsx3.init()
speaker.setProperty('rate', 1500)   # speed
speaker.setProperty('volxume', 300.0) # volume

speaker.say(text)
speaker.runAndWait()