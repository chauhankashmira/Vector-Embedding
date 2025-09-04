# Vector-Embedding


Text Embedding with OpenAI API

This Python script uses the [OpenAI Python SDK](https://github.com/openai/openai-python) to generate a text embedding for a given input string using the `text-embedding-3-small` model.


Script:

1. Initializes the OpenAI client.
2. Sends a string (`"Kash Loves Flowers"`) to the embedding endpoint.
3. Prints out the resulting embedding vector.

📦 Requirements

* Python 3.7+
* `openai` Python package

🔧 Installation


Install dependencies:

   ```bash
   pip install openai
   ```

Set your OpenAI API Key:
  Do NOT use mentioned API Key as after testing it has be revoked and will NOT work for you.
  
You can set your API key as an environment variable rather than hardcoding it.

   Option A: Set in your environment

   ```bash
   export OPENAI_API_KEY=your-api-key-here
   ```

   Option B: Use `.env` file (requires `python-dotenv`)

   ```bash
   pip install python-dotenv
   echo "OPENAI_API_KEY=your-api-key-here" > .env
   ```


📄 Usage

```bash
python vector_embedding.py
```

