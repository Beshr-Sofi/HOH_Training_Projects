# 🤖 Telegram Vocabulary Assistant — n8n Workflow

An automated **Telegram bot** built using **n8n** that helps English learners improve their vocabulary.  
It receives a word from the user, generates a **meaning**, **example sentence**, and **pronunciation audio**, then saves the data in **Google Sheets** for review.

---

## 📘 Overview

**Workflow Name:** Telegram Vocabulary Assistant  
**Platform:** [n8n.io](https://n8n.io)  
**Purpose:** Automate a Telegram bot for learning English vocabulary.

---

## 🧩 Features

- ✅ Receives a word from Telegram users via **Telegram Trigger Node**  
- 🧠 Uses **Groq API** (OpenAI-compatible) to generate:
  - A simple word definition  
  - An example sentence
- 🔊 Converts the generated text to audio pronunciation using **Google Gemini TTS API**
- 📋 Logs every searched word into **Google Sheets**
- 🚫 Detects invalid input (multiple words) and responds with a helpful message

---

## ⚙️ Workflow Structure

| Step | Node | Function |
|------|------|-----------|
| 1 | **Telegram Trigger** | Listens for messages from users |
| 2 | **IF Node** | Checks if input is a single valid word |
| 3 | **Groq API Request** | Generates the word meaning |
| 4 | **Groq API Request (Example)** | Generates an example sentence |
| 5 | **Gemini API Request** | Converts the text to audio (pronunciation) |
| 6 | **Code Node** | Processes base64 audio to WAV format |
| 7 | **Telegram Nodes** | Sends meaning, example, and pronunciation back to the user |
| 8 | **Google Sheets Node** | Logs the word and date |

---

## 🧠 APIs Used

### 1. **Groq API (OpenAI-compatible)**
Used for generating simple and clear English definitions and examples.

### 2. **Google Gemini TTS**
Used to generate realistic pronunciation audio for each word.

### 3. **Telegram Bot API**
Used to receive and send messages to users.

---

## 🧰 Requirements

Before running the workflow, make sure you have:
- An **n8n instance** (self-hosted or cloud)
- A **Telegram Bot Token** (from [@BotFather](https://t.me/BotFather))
- A **Groq API Key**
- A **Google Gemini API Key**
- A **Google Sheets** document for storing vocabulary logs

