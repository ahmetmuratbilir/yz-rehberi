# run-llama/llama_index

> LlamaIndex is the document processing platform for AI

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/run-llama/llama_index |
| Dal | [06-rag-veri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `233e7d8c519aebd642f933b459ebf30775297ee5` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 53.010 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 532.2 MB |
| Son push | 2026-11-26 |
| Konular | agents, application, data, fine-tuning, framework, llamaindex, llm, multi-agents, rag, vector-database |
| Kopya | 1500 dosya, 1.5 MB; 1610 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

LlamaIndex Framework (by LlamaIndex, the company behind LlamaParse) is an open-source framework to build agentic applications. You can use LlamaParse with this framework or on its 

## Hangi işte kullanılır?

- [06.1 · Belgelerimle konuşan bir asistan (RAG)](../../06-rag-veri/GOREVLER.md#k06-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**💻 Example Usage**

```sh
# custom selection of integrations to work with core
pip install llama-index-core
pip install llama-index-llms-openai
pip install llama-index-llms-ollama
pip install llama-index-embeddings-huggingface
```

**💻 Example Usage**

```python
import os

os.environ["OPENAI_API_KEY"] = "YOUR_OPENAI_API_KEY"

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader("YOUR_DATA_DIRECTORY").load_data()
index = VectorStoreIndex.from_documents(documents)
```

**💻 Example Usage**

```python
from llama_index.core import Settings, VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from transformers import AutoTokenizer

# set the LLM
Settings.llm = Ollama(
    model="llama-3.1:latest",
    request_timeout=360.0,
)

# set tokenizer to match LLM
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- LLMs are a phenomenal piece of technology for knowledge generation and reasoning. They are pre-trained on large amounts of publicly available data.
- How do we best augment LLMs with our own private data?
- Offers data connectors to ingest your existing data sources and data formats (APIs, PDFs, docs, SQL, etc.).
- Provides ways to structure your data (indices, graphs) so that this data can be easily used with LLMs.
- Provides an advanced retrieval/query interface over your data: Feed in any LLM input prompt, get back retrieved context and knowledge-augmented output.
- Allows easy integrations with your outer application framework (e.g. with LangChain, Flask, Docker, ChatGPT, or anything else).

## README başlıkları (içerik haritası)

- 🗂️ LlamaIndex Framework 🦙
    - LlamaParse (document agent platform)
    - Important Links
  - 🚀 Overview
    - Context
    - Proposed Solution
  - 💡 Contributing
  - 📄 Documentation
  - 💻 Example Usage
  - A note on Verification of Build Assets

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/run-llama__llama_index/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile run-llama/llama_index`
