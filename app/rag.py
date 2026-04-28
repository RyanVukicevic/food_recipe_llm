from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate

from app.template import recipe_template

MAX_TOKENS = 512

def build_rag(model, tokenizer, retriever):
    #huggingface text-generation pipeline
    pipe = pipeline(

    #huggingface wrapper to generate text from phi llm
    task="text-generation",

    model=model,
    tokenizer=tokenizer,
    max_new_tokens=MAX_TOKENS,

    #controls randomness in generation output
    #0 is very deterministic, 1 is very random
    #0.2 is low randomness, more focused, consistent output
    temperature=0.2,

    #maps next token to probability distribution and so it has a chance
    #not to always pick the top, encourages creativity 
    do_sample=True,

    pad_token_id=tokenizer.eos_token_id,

    #return only llm generated output, not [all input] + response
    return_full_text=False
)


    llm = HuggingFacePipeline(pipeline=pipe)

    #prompt template
    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=recipe_template(),
    )

    #convert retrieved docs into a single string for context
    def format_docs(docs, max_chars=2000):
        text = "\n\n".join(getattr(d, "page_content", str(d)) for d in docs)
        return text[:max_chars]


    chain = (
    {
        "context": retriever | (lambda docs: format_docs(docs, max_chars=2000)),
        "question": lambda x: x,
    }
    | prompt
    | llm
)


    return chain
