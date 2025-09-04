from openai import OpenAI

import os

#do NOT use this API Key for your project as after testing it has been revoked. You can generate yours from OpenAI API page.
os.environ["OPENAI_API_KEY"] = "sk-proj-1YWuUSo123Y0LLAkbhxdA-hn3thXwewew9rz6h6Gi5QRCF9pa34jMzL5lPyAxPe9S8Xki-ih8d3V1DiXauT3BlbkFJR38d_UrCrtZap7C9X4ii3IbJqVZrX5imjInVcpDK-INUtFxyYZvGnLN2o-Iu6F6imC2R4pdbUA"


client = OpenAI()

response = client.embeddings.create(
    input = "Kash Loves Flowers",
    model = "text-embedding-3-small"

)

print(response.data[0].embedding)
