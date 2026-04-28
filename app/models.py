


from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# best overall quality/instruction-following here, but slowest to generate
# 3.8B params, instruction-tuned, long 128K context
MODEL_NAME = "microsoft/Phi-3-mini-128k-instruct"

# faster and lighter, but weaker outputs than Phi-3
# 1.1B chat model, decent for quick pipeline tests
# MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

# very small baseline for proving the pipeline runs end-to-end
# weakest for recipe prompting/instruction following since it's not really a chat/instruct model
# MODEL_NAME = "disti lgpt2"

def load_llm(): 
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
        model.config.pad_token_id = tokenizer.eos_token_id

    return model, tokenizer
