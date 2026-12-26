# n8n Personal Assistant

A friendly chat UI built with [Streamlit](https://ankit-n8n-assistant.streamlit.app/~/+/) connected to a published [n8n](https://anku222.app.n8n.cloud/home) AI Agent webhook for expenses, Gmail, Calendar, Notes, Tasks, and Google Sheets.

> **Note on screenshots:** These 5 images are attached in our chat (`n8n ss.png` through `n8n ss5.png`). To show them inside GitHub's `README.md`, save them in your repo (for example under `assets/`) and update the image paths below if needed (e.g. `./assets/n8n-ss1.png`).

---
![Home & Voice UI](./assets/n8n-ss1.png)
![Calendar Lookup](./assets/n8n-ss2.png)
![Email Digest](./assets/n8n-ss3.png)
![Sheet Creation Chat](./assets/n8n-ss4.png)
![Google Sheets Tabs](./assets/n8n-ss5.png)
## Explain It Like I'm 10

Imagine you have a super-smart robot helper sitting inside a clubhouse (**n8n**), and you have a walkie-talkie screen on your desk (**Streamlit**).

1. You type a question (or tap **🎙️ Speak** and talk) into the chat box, or click a shortcut like **Expense summary** or **Today's schedule**.
2. Your screen packs your message into a digital envelope (JSON) along with a `sessionId` so the robot remembers what you just asked.
3. The envelope zooms through a **Webhook** door into your n8n clubhouse.
4. The **AI Agent** reads your message, checks its memory, and picks the right tool—like Gmail, Calendar, or Google Sheets.
5. The robot sends the answer back through **Respond to Webhook**, and your screen pops it up in a clean chat bubble.

---

## Visual Walkthrough (From Your Screenshots)

| Screenshot | What It Shows |
| :--- | :--- |
| `n8n ss.png` (Home & Voice UI) | Warm cream-and-gradient chat UI with **Workspace** sidebar presets, **🎙️ Speak** mic button, and greeting header ([source 1](https://github.com/ajoshi222)). |
| `n8n ss2.png` (Calendar Lookup) | Answering *"What is on my calendar today?"* with timed events and descriptions ([source 2](https://github.com/ajoshi222/n8n-personal-assistant)). |
| `n8n ss3.png` (Email Digest) | Summarizing unread important Gmail messages (including security alerts and newsletters) ([source 3](https://github.com/copilot)). |
| `n8n ss4.png` (Sheet Creation Chat) | Creating a new sheet tab from chat (*"create a Google sheet name of December"* → `Created.`) ([source 4](https://github.com/issues)). |
| `n8n ss5.png` (Google Sheets Tabs) | The resulting `December` tab inside the workbook alongside `Sheet1`, `Total_Summary`, and `Google sheet` ([source 5](https://github.com/pulls)). |

---

## How Everything Connects (Step-by-Step Workflow)

1. **User Input (`app.py`)**
   - You send text via `Message Personal Assistant...`, click a sidebar preset (*Expense summary*, *Pending tasks*, *Email digest*, *Today's schedule*), or speak with **🎙️ Speak**.
2. **Webhook Request**
   - `app.py` sends a `POST` payload (`chatInput`, `message`, `sessionId`) to `N8N_WEBHOOK_URL`.
3. **n8n Trigger & Memory**
   - The `Webhook` node receives the request; **Simple Memory** keeps conversation context keyed by `sessionId`.
4. **Tool Execution in n8n**
   - **Gmail / Calendar tools** fetch digests and schedules.
   - **Google Sheets tools** create new tabs (`Sheet Within Document` → `Create`) and append/update rows.
5. **Response & Rendering**
   - `Respond to Webhook` returns the agent reply, and `app.py` renders it in styled user/assistant bubbles while preserving history.

---

## Repo Structure

| File | Role |
| :--- | :--- |
| `app.py` | Streamlit chat UI, sidebar presets, voice mic component, and webhook client. |
| `main.py` | Starter/secondary entry script. |
| `sysprompt.md` | System instructions and tool-usage rules for the n8n AI Agent. |
| `test_webhook.py` | Quick CLI check to verify webhook reachability and response shape. |
| `requirements.txt` | Python dependencies (`streamlit`, `requests`, etc.). |
| `pyproject.toml` | Project metadata and configuration. |
| `.streamlit/config.toml` | Streamlit theme and app configuration. |

---

## Setup & Run

```bash
git clone [https://github.com/ajoshi222/n8n-personal-assistant.git](https://github.com/ajoshi222/n8n-personal-assistant.git)
cd n8n-personal-assistant
pip install -r requirements.txt
