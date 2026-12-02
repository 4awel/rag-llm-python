curl -X POST "http://127.0.0.1:8000/api/chat/file" \
  -F 'question=Прочитай файл и дай мне основное содержание о парне по его резюме и скажи стоит брать его на работу?' \
  -F 'file=@app/assets/resume.txt' \
