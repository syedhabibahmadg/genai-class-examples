# GenAI Class Examples

Two Python examples show how to send a single prompt and a list of chat messages to Gemini using LangChain.

## Setup on Windows

From the repository folder, create and activate a virtual environment in PowerShell, then install the dependencies.

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -U -r requirements.txt
```

Copy the environment template and open it in your editor.

```powershell
Copy-Item .env.example .env
notepad .env
```

Replace `your_google_api_key_here` with your Google Gemini API key and save `.env`. Git ignores `.env`, so the key stays local.

## Run the examples

```powershell
python chat_invoke.py
python messages.py
```
