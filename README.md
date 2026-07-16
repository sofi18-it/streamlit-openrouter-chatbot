# OpenRouter AI Chatbot

AI чатбот, створений за допомогою Streamlit та OpenRouter API.

## Можливості

- 💬 Спілкування з AI
- 🤖 Вибір моделі OpenRouter
- 🎓 Режими асистента:
  - Python tutor
  - Code reviewer
  - Study assistant
- 🌡️ Налаштування Temperature
- 📥 Експорт історії діалогу у Markdown

## Запуск локально

1. Клонуйте репозиторій:

```bash
git clone <посилання-на-репозиторій>
```

2. Встановіть залежності:

```bash
pip install -r requirements.txt
```

3. Додайте OpenRouter API Key у `.streamlit/secrets.toml`:

```toml
OPENROUTER_API_KEY="your_api_key"
```

4. Запустіть застосунок:

```bash
streamlit run app.py
```

## Деплой

Застосунок можна задеплоїти на Streamlit Community Cloud, використовуючи Secrets для зберігання `OPENROUTER_API_KEY`.

## Технології

- Python
- Streamlit
- Requests
- OpenRouter API