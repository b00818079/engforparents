// Статистика для приложения English (Татьяна и Валерий).
// Вставьте этот код в Google Таблице: Расширения → Apps Script, затем Развернуть → Новое развертывание → Веб-приложение.
const HEAD = ["Время", "Кто", "Тип", "Урок", "Упражнение", "Тема", "Задание", "Ответ", "Правильный ответ", "Верно (1/0)", "Режим"];

function sheet_() {
  const ss = SpreadsheetApp.openById("1L3OXk-Ru__Rok9etS9LgIjRYX8uXeY0wrM4YxRgkncQ");
  let sh = ss.getSheetByName("Ответы");
  if (!sh) { sh = ss.getSheets()[0]; sh.setName("Ответы"); if (sh.getLastRow() === 0) sh.appendRow(HEAD); sh.setFrozenRows(1); }
  if (!ss.getSheetByName("Сводка")) {
    const s = ss.insertSheet("Сводка");
    s.getRange("A1").setValue("Точность по темам (1 = 100%)");
    s.getRange("A2").setFormula("=QUERY(Ответы!A:K;\"select B, F, avg(J), count(J) where C = 'answer' group by B, F order by B, avg(J) label avg(J) 'Точность', count(J) 'Ответов'\";1)");
    s.getRange("G1").setValue("Последние 7 дней: ответов по людям");
    s.getRange("G2").setFormula("=QUERY(Ответы!A:K;\"select B, count(J), avg(J) where C = 'answer' and A > '\"&TEXT(TODAY()-7;\"yyyy-mm-dd\")&\"' group by B label count(J) 'Ответов', avg(J) 'Точность'\";1)");
  }
  return sh;
}

function doPost(e) {
  const rows = JSON.parse(e.postData.contents || "[]");
  const sh = sheet_();
  const data = (Array.isArray(rows) ? rows : [rows]).map(r => [r.ts, r.user, r.type, r.lesson, r.exercise || "", r.topic || "", r.item || "", r.answer || "", r.right || "", r.correct, r.mode || ""]);
  if (data.length) sh.getRange(sh.getLastRow() + 1, 1, data.length, HEAD.length).setValues(data);
  return ContentService.createTextOutput("ok");
}

function doGet() { sheet_(); return ContentService.createTextOutput("English stats: ok"); }
