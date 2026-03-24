from transformers import AutoTokenizer,AutoModel
tokenizer = AutoTokenizer.from_pretrained('./huggingface1/bert-base-chinese')
model = AutoModel.from_pretrained('./huggingface1/bert-base-chinese')
print(model)