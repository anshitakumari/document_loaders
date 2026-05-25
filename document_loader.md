## Document loaders 

1. TextLoaders
2. PyPDFLoader
3. WebBaseLoader
4. CSVLoader

Document {
    page_content = "the actual page content"
    meta_data - ("source": "filename.pdf", ....)
}

pdf/txt/s3/db -> commmon file -> documents

## TextLoaders: ideal for chat logs, scraped text, transcripts, code snippets, or any plain text data into a langchain pipeline

##PyPDFLoader: documentsloader in langchain user to load content from PDF files and convert each page into document loaders. 
limitations: not great for scanned PDF or complex layout

NOW:

```from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader```

using this piece for loading even 3 documents is not compatible and it takes a lot of time to load such big files, which slows the system, so the better alternative we can use it: lazy load
 
# load() 

- Eager Loading (loads everything at once)
- Retums: A list of Document objects.
- Loads all documents immediately into memory.
Best when:
- The number of documents is small
- You want everything loaded upfront

# lazy_load() 

- Lazy Loading (loads on demand).
- Retums: A generator of Document objects.
- Documents are not all loaded at once, they're fetched one at a time as needed.
Best when:
- You're dealing with large documents or lots of files.
- You want to stream processing (eg, chunking, embedding) without using lots of memory.

## WebBaseLoader
1. defintion: is a document loader in LangChain used to load and extract text content from web pages (URLs).
It uses BeautifulSoup under the hood to parse HTML and extract visible text.
2. When to Use: For blogs, news articles, or public websites where the content is primarily text-based and static.
3. Limitations:
- Doesn't handle JavaScript-heavy pages well (use SeleniumURLLoader for that).
- Loads only static content (what's in the HTML, not what loads after the page renders).

# sources 

Code - https://github.com/campusx-official/l...
Relevant Docs: https://python.langchain.com/docs/con...
My Notes: https://learnwith.campusx.in/products...