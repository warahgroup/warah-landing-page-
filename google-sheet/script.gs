/** WARAH AI Solutions: saves each website enquiry as a row in this Google Sheet. */
const TAB = 'Leads';
const COLUMNS = ['Received', 'Name', 'Company', 'Email', 'Phone', 'Employees', 'Free agents wanted', 'Message', 'Language', 'Status'];

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.website) return reply({ ok: true }); // hidden field: only spam bots fill it
    if (!d.name || !d.company || !d.email || !d.phone) return reply({ ok: false });
    lock.waitLock(20000);
    const book = SpreadsheetApp.getActiveSpreadsheet();
    let sheet = book.getSheetByName(TAB);
    if (!sheet) {
      sheet = book.insertSheet(TAB);
      sheet.appendRow(COLUMNS);
      sheet.setFrozenRows(1);
      sheet.getRange(1, 1, 1, COLUMNS.length).setFontWeight('bold');
    }
    sheet.appendRow([new Date()].concat(
      [d.name, d.company, d.email, d.phone, d.size, d.agents, d.message, d.language].map(clean), 'New'));
    SpreadsheetApp.flush();
    return reply({ ok: true });
  } catch (err) {
    console.error(err);
    return reply({ ok: false });
  } finally {
    lock.releaseLock();
  }
}

// Keeps text as text, so nobody can send a formula (or lose the + in a phone number).
function clean(v) {
  const s = String(v == null ? '' : v).slice(0, 2000);
  return /^[=+\-@\t\r]/.test(s) ? "'" + s : s;
}

function reply(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
