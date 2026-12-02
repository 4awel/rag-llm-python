<!-- Для того чтобы окружение установить -->
python3 -m venv .venv
source .venv/bin/activate

<!-- Установить зависимости -->
pip install openai python-dotenv pydantic

<!-- Проверить путь окружения -->
which python