# import os, json
# from dotenv import load_dotenv
# from openai import OpenAI, NotFoundError

# load_dotenv(override=True)

# client = OpenAI(
#     api_key=os.environ["LLM_API_KEY"],
#     base_url=os.environ["LLM_URL"],
# )

# for m in client.models.list():
#     print(m.id)

# text = open("assets/resume.txt", encoding="utf-8").read()

# try:
#     response = client.chat.completions.create(
#         model=os.environ["LLM_MODEL"],
#         response_format={"type": "json_object"},
#         messages=[
#             {
#                 "role": "system",
#                 "content": (
#                     "Извлеки из резюме всю значимую информацию и верни только JSON, "
#                     "без пояснений. Если данных нет, ставь null. Ничего не выдумывай."
#                 ),
#             },
#             {"role": "user", "content": text},
#         ],
#     )
# except NotFoundError as e:
#     print(f"Ошибка: {e}")
#     raise SystemExit(1)

# data = json.loads(response.choices[0].message.content)
# print(json.dumps(data, ensure_ascii=False, indent=2))