# Customer Reply Assistant

This app helps small shops reply to customer messages. You paste your shop information and the customer's message, and it writes a draft reply.

## How it works

It uses three AI agents:

1. **Message Reader** finds out what the customer is asking.
2. **Reply Writer** writes a short reply using the shop information.
3. **Checker** compares the reply with the shop information and fixes mistakes.

## Tools used

- Python
- Streamlit
- CrewAI
- Groq (openai/gpt-oss-120b)

## Files

- `app.py` - the app code
- `requirements.txt` - libraries needed

## How to deploy

1. Upload the files to a GitHub repository.
2. Create a new app on Streamlit Community Cloud from that repository.
3. Choose Python 3.12 in the advanced settings.
4. Add your key in the app's secrets:

```
GROQ_API_KEY = "your_key_here"
```

Do not upload your API key to GitHub.

## How to use

1. Write your items, prices, timings and delivery details in the first box.
2. Paste the customer's message in the second box.
3. Click **Write reply**.
4. Read the reply before sending it.

## Limitations

- The AI can make mistakes, so always check the reply.
- Shop information is not saved.
- It is not connected to WhatsApp or Instagram.
- There are no separate logins for different shops.

## Future improvements

- Save each shop's menu
- Add login
- Connect with WhatsApp
