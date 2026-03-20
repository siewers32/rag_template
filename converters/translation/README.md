## Vertalen

### Intstallatie
* `uv venv --python=3.12 .venv`
* `source .venv/bin/activate`     
* `(uv) pip install transformers torch torchvision torchaudio sentencepiece sacremoses`

* Gebruik de Helsinki-NLP (MarianMT) via de transformers bibliotheek. Dit past perfect bij huidige PyTorch/Mac Silicon setup:

* Chunking: Verdeel de Markdown in stukjes (bijv. per paragraaf).

* Helsinki-NLP: Vertaal elk stukje naar het Nederlands met behulp van de GPU (device="mps").

* Embedding: Maak een vector van de Nederlandse tekst (gebruik hiervoor een model dat goed is in Nederlands, zoals paraphrase-multilingual-MiniLM-L12-v2).

* Postgres: Sla de Nederlandse tekst en de vector op.