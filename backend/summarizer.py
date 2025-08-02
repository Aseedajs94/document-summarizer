from transformers import pipeline

# Use a smaller, faster model (or replace with "facebook/bart-large-cnn" if needed)
summarizer = pipeline("summarization", model="t5-small")


def chunk_text(text, max_words=700):
    words = text.split()
    chunks = []
    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i:i+max_words])
        chunks.append(chunk)
    return chunks

def summarize_text(text):
    chunks = chunk_text(text)
    summaries = []
    for i, chunk in enumerate(chunks):
        try:
            summary = summarizer(chunk, max_length=150, min_length=40, do_sample=False)
            summaries.append(f"▪ Chunk {i+1}:\n{summary[0]['summary_text']}")
        except Exception as e:
            summaries.append(f"[Error summarizing chunk {i+1}: {str(e)}]")
    return "\n\n".join(summaries)
