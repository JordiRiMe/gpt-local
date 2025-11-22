# GPT Local

Deploy the GPT-oss 20b model locally and run it as as an API.

![Ollama](https://img.shields.io/badge/ollama-%23000000.svg?style=for-the-badge&logo=ollama&logoColor=white)
![ChatGPT](https://img.shields.io/badge/chatGPT-74aa9c?style=for-the-badge&logo=openai&logoColor=white)
[![Licence](https://img.shields.io/github/license/Ileriayo/markdown-badges?style=for-the-badge)](./LICENSE)

## 🚀 Features

The LLM model is pulled and deployed with [Ollama](https://ollama.com/). It is ran by [FastAPPI](https://fastapi.tiangolo.com/).

## Running the API

To run the server run the following command:

```
fastapi dev main.py
```

Then you can checkout and test the API through its interactive API docs endpoint: `http://127.0.0.1:8000/docs`.