from markitdown import MarkItDown

markitdown = MarkItDown()
result = markitdown.convert("ebook.epub")
# De magie zit in de .text_content property
markdown_output = result.text_content

# Opslaan als een .md bestand
with open("output.md", "w", encoding="utf-8") as f:
    f.write(markdown_output)

print("Bestand succesvol opgeslagen!")