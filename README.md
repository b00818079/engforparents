# English for parents

Приложение для Татьяны и Валерия: карта уроков, видео (грамматика, слова, мультик), упражнения с баллами, словарь, «мои ошибки» и статистика.

- Сайт: GitHub Pages из ветки `main` (корень).
- Уроки: `tools/content.py` → `python3 tools/build_data.py` → `data/lessons.json` и озвучка `audio/`.
- Видео: `videos/lNN-*.mp4` (720p).
- Статистика: `backend/` (Google Apps Script), адрес в `config.js`.
