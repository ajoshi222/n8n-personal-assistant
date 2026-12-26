# n8n Personal Assistant

A friendly chat UI built with [Streamlit](https://ankit-n8n-assistant.streamlit.app/~/+/) connected to a published [n8n](https://anku222.app.n8n.cloud/home) AI Agent webhook for expenses, Gmail, Calendar, Notes, Tasks, and Google Sheets.

> **Note on screenshots:** These 5 images are attached in our chat (`n8n ss.png` through `n8n ss5.png`). To show them inside GitHub's `README.md`, save them in your repo (for example under `assets/`) and update the image paths below if needed (e.g. `./assets/n8n-ss1.png`).

---

## Workflow


Imagine you have a super-smart robot helper sitting inside a clubhouse (**n8n**), and you have a walkie-talkie screen on your desk (**Streamlit**).

1. You type a question (or tap **🎙️ Speak** and talk) into the chat box, or click a shortcut like **Expense summary** or **Today's schedule**.
2. Your screen packs your message into a digital envelope (JSON) along with a `sessionId` so the robot remembers what you just asked.
3. The envelope zooms through a **Webhook** door into your n8n clubhouse.
4. The **AI Agent** reads your message, checks its memory, and picks the right tool—like Gmail, Calendar, or Google Sheets.
5. The robot sends the answer back through **Respond to Webhook**, and your screen pops it up in a clean chat bubble.

---
<details open>
  <summary><strong>Visual Walkthrough (Click to expand / collapse)</strong></summary>
  <br>
  <div style="border: 1px solid #d0d7de; border-radius: 10px; padding: 16px;">
    <p><strong>1. Home &amp; Voice UI</strong> — Warm cream-and-gradient chat UI, Workspace presets, and Speak mic.</p>
    <img src="https://github.com/user-attachments/assets/..." alt="n8n ss" width="100%" />
    <hr />
    <p><strong>2. Calendar Lookup</strong> — Today's events and descriptions from Google Calendar.</p>
    <img src="https://github.com/user-attachments/assets/..." alt="Calendar Lookup" width="100%" />
    <hr />
    <p><strong>3. Email Digest</strong> — Summary of unread important Gmail messages.</p>
    <img src="https://github.com/user-attachments/assets/..." alt="Email Digest" width="100%" />
    <hr />
    <p><strong>4. Sheet Creation Chat</strong> — Creating the <code>December</code> tab via chat.</p>
    <img src="https://github.com/user-attachments/assets/..." alt="Sheet Creation Chat" width="100%" />
    <hr />
    <p><strong>5. Google Sheets Tabs</strong> — Resulting <code>December</code> tab inside the workbook.</p>
    <img src="https://github.com/user-attachments/assets/..." alt="Google Sheets Tabs" width="100%" />
  </div>
</details>
## Visual Walkthrough (From Your Screenshots)

| Screenshot | What It Shows |
| :--- | :--- |
| `n8n ss.png` (Home & Voice UI) | Warm cream-and-gradient chat UI with **Workspace** sidebar presets, **🎙️ Speak** mic button, and greeting heade <img width="1906" height="860" alt="n8n ss" src="https://github.com/user-attachments/assets/2a7af584-5b41-4a00-8d61-49ca25e9df40" />
|
| `n8n ss2.png` (Calendar Lookup) | Answering *"What is on my calendar today?"* with timed events and descriptions ([
<img width="1307" height="836" alt="Screenshot 2026-12-26 160218" src="https://github.com/user-attachments/assets/35bca9af-abc3-4e79-b25d-794eec337c11" /> 
|

.|
| `n8n ss3.png` (Email Digest) | Summarizing unread important Gmail messages (including security alerts and newsletters) <img width="1287" height="743" alt="Screenshot 2026-12-26 160237" src="https://github.com/user-attachments/assets/2f6b2d85-f933-41d5-901c-8a0637b735b7" />

. |
| `n8n ss4.png` (Sheet Creation Chat) | Creating a new sheet tab from chat (*"create a Google sheet name of December"* → `Created.`) <img width="1078" height="618" alt="Screenshot 2026-12-26 162629" src="https://github.com/user-attachments/assets/d364ac49-c870-4ce5-9c97-8f2070d6bfa1" />
. |
| `n8n ss5.png` (Google Sheets Tabs) | The resulting `December` tab inside the workbook alongside `Sheet1`, `Total_Summary`, and `Google sheet` <img width="1042" height="721" alt="n8n ss5" src="https://github.com/user-attachments/assets/37e4c1d8-7825-4a25-b17d-7a97c136af37" />
 |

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
