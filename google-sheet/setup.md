# Connect the website form to your Google Sheet

1. Open https://sheets.new and name the sheet "WARAH website leads".
2. In the menu choose Extensions, then Apps Script.
3. Delete what is there, paste everything from `script.gs` (in this folder), and save.
4. Click Deploy, then New deployment, and choose the type Web app.
5. Set "Execute as" to Me and "Who has access" to Anyone. Click Deploy and allow access.
6. Copy the Web app URL (it ends in `/exec`) and send it in the project thread, or paste it between the quotes after `SHEET_URL` in `index.html`.

"Anyone" lets website visitors send the form. It does not let them open your sheet.

Each enquiry becomes a row in a tab called Leads. To get an Excel file, choose File, Download, Microsoft Excel.
