from huggingface_hub import HfApi

TOKEN = "YOUR_HUGGINGFACE_TOKEN_HERE"
api = HfApi(token=TOKEN)
info = api.whoami()
print("Username:", info["name"])
print("Full info:", info)
