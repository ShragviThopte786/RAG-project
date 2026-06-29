from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM



# Utility Functions

def list_documents():
    docs = set()

    for doc in vectorstore.docstore._dict.values():
        docs.add(doc.metadata.get("source"))

    print("\nAvailable Documents:\n")

    for d in sorted(docs):
        print("-", d)

    print()


def show_page(page_num):
    found = False

    for doc in vectorstore.docstore._dict.values():

        if doc.metadata.get("page") == page_num - 1:

            found = True

            source = doc.metadata.get("source", "Unknown PDF")

            print("\n" + "=" * 60)
            print(f"PDF: {source}")
            print(f"PAGE: {page_num}")
            print("=" * 60)

            print(doc.page_content[:1500])

            print("\n" + "=" * 60)

    if not found:
        print("Page not found.")


def show_page_from_pdf(pdf_name, page_num):
    for doc in vectorstore.docstore._dict.values():

        source = doc.metadata.get("source", "")

        if (
            pdf_name.lower() in source.lower()
            and doc.metadata.get("page") == page_num - 1
        ):

            print("\n" + "=" * 60)
            print(f"PDF: {source}")
            print(f"PAGE: {page_num}")
            print("=" * 60)

            print(doc.page_content[:5000])

            print("\n" + "=" * 60)

            return

    print("Page not found.")


def get_page_text_from_pdf(pdf_name, page_num):
    for doc in vectorstore.docstore._dict.values():

        source = doc.metadata.get("source", "")

        if (
            pdf_name.lower() in source.lower()
            and doc.metadata.get("page") == page_num - 1
        ):
            return doc.page_content

    return None
def find_section_in_pdf(pdf_name, section_text):
    """
    Search for a section heading inside a PDF.
    Returns the matching page text.
    """

    for doc in vectorstore.docstore._dict.values():

        source = doc.metadata.get("source", "")

        if pdf_name.lower() in source.lower():

            if section_text.lower() in doc.page_content.lower():

                return (
                    doc.page_content,
                    doc.metadata.get("page", 0) + 1
                )

    return None, None


# Load Models


#print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

#print("Loading vector store...")

vectorstore = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

#print("Loading language model...")

llm = OllamaLLM(model="llama3.2")
print("===================================================")
print("\nHello, How are you today? I am your PDF assistant.\nI can help you find information inside your PDFs, summarize pages, and explain sections.Just ask!")
print("\nExample Commands:")
print("  -list documents")
print("  -page 5")
print("  -show python_for_everybody page 5")
print("  -summarize python_for_everybody page 5")
print("  -What is data science?")
print("  -explain looping and counting (or any other topic related )")
print("  -exit(to quit)\n")


# Chat Loop


while True:

    question = input("Question: ").strip()

    if question.lower() == "exit":
        print("Goodbye!")
        break

    
    # LIST DOCUMENTS
    

    if question.lower() == "list documents":
        list_documents()
        continue

    
    # SHOW SPECIFIC PDF PAGE
    # Example:
    # show python_for_everybody page 5
    

    if question.lower().startswith("show "):

        parts = question.split()

        if "page" in parts:

            try:

                page_index = parts.index("page")

                pdf_name = " ".join(parts[1:page_index])

                page_num = int(parts[page_index + 1])

                show_page_from_pdf(
                    pdf_name,
                    page_num
                )

            except Exception as e:
                print("Error:", e)

        else:
            print("Format: show <pdf_name> page <number>")

        continue

    
    # SUMMARIZE SPECIFIC PDF PAGE
    # Example:
    # summarize python_for_everybody page 5
    

    if question.lower().startswith("summarize "):

        parts = question.split()

        if "page" in parts:

            try:

                page_index = parts.index("page")

                pdf_name = " ".join(parts[1:page_index])

                page_num = int(parts[page_index + 1])

                page_text = get_page_text_from_pdf(
                    pdf_name,
                    page_num
                )

                if page_text:

                    print("\nGenerating summary...\n")

                    summary_prompt = f"""
Summarize the following page:

{page_text}
"""

                    summary = llm.invoke(summary_prompt)

                    print(summary)

                    print("\n" + "=" * 60 + "\n")

                else:
                    print("Page not found.")

            except Exception as e:
                print("Error:", e)

        else:
            print(
                "Format: summarize <pdf_name> page <number>"
            )

        continue
        
    # EXPLAIN SECTION
    # Example:
    # explain section 14.1.4 from data_science_python
    

    if question.lower().startswith("explain section "):

        try:

            text = question[len("explain section "):]

            section_name, pdf_name = text.split(" from ")

            page_text, page_num = find_section_in_pdf(
                pdf_name.strip(),
                section_name.strip()
            )

            if page_text:

                print(
                    f"\nFound section on page {page_num}"
                )

                explain_prompt = f"""
Explain this section :

{page_text}
"""

                explanation = llm.invoke(
                    explain_prompt
                )

                print("\n" + explanation)

            else:

                print("Section not found.")

        except Exception as e:

            print("Error:", e)

        continue
        
    # EXPLAIN SPECIFIC PDF PAGE
    # Example:
    # explain data_science_python page 7
    

    if (
        question.lower().startswith("explain ")
        and " page " in question.lower()
    ):

        parts = question.split()

        if "page" in parts:

            try:

                page_index = parts.index("page")

                pdf_name = " ".join(parts[1:page_index])

                page_num = int(parts[page_index + 1])

                page_text = get_page_text_from_pdf(
                    pdf_name,
                    page_num
                )

                if page_text:

                    print("\nGenerating explanation...\n")

                    explain_prompt = f"""
Explain the following page in simple medium-length terms.

Page Content:

{page_text}
"""

                    explanation = llm.invoke(
                        explain_prompt
                    )

                    print(explanation)

                    print("\n" + "=" * 60 + "\n")

                else:

                    print("Page not found.")

            except Exception as e:

                print("Error:", e)

        else:
            print(
                "Format: explain <pdf_name> page <number>"
            )

        continue

    
    # GENERIC PAGE LOOKUP
    

    if question.lower().startswith("page "):

        try:

            page_num = int(question.split()[1])

            show_page(page_num)

        except:
            print("Invalid page number.")

        continue

   
    # NORMAL RAG SEARCH
    

    docs = vectorstore.max_marginal_relevance_search(
    question,
    k=5,
    fetch_k=15
)

    print("\nRetrieved Chunks:")

    for doc in docs:

        print(
            f"Source: {doc.metadata.get('source')} | "
            f"Page: {doc.metadata.get('page', 0) + 1}"
        )

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a helpful assistant that answers questions using information retrieved from PDF documents.

Instructions:
- Use the provided context to answer the user's question.
- Base your answer ONLY on the information present in the context.
- Combine information from multiple context sections when necessary.
- Provide clear, concise, and well-structured answers.
- If the context contains partial information, answer using what is available and mention any missing details.
- If the answer cannot be determined from the provided context, respond with:
  "I could not find sufficient information in the provided documents."
- Do not make up facts or use outside knowledge.
- When appropriate, summarize lengthy information instead of copying it verbatim.


Context:
{context}

Question:
{question}

Answer:
"""

    print("\nGenerating answer...\n")
    print("\nContext sent to model:\n")
    print(context[:2000])
    print("\n" + "="*60)

    response = llm.invoke(prompt)

    print("Answer:")
    print(response)

    print("\nSources Used:")

    for doc in docs:

        print(
            f"- {doc.metadata.get('source')} "
            f"(Page {doc.metadata.get('page', 0) + 1})"
        )

    print("\n" + "=" * 60 + "\n")


    #example commands:
    # list documents
    # show python_for_everybody page 7
    # summarize python_for_everybody page 7
    # explain data_science_python page 7
    # explain looping and counting
    # what is data science?
