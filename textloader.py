from langchain_community.document_loaders import TextLoader

#create an object instance for text loader
loader = TextLoader('soldier.txt', encoding='utf-8')
#there is a function called load(), so call it for the object and store it somewhere for further printing
doc = loader.load()
print(doc[0].pagecontent)
print(doc[0].metadata)

