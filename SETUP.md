# On-site reservations + emails — one-time setup (by gromadchuka@gmail.com)

1. Logged in as gromadchuka@gmail.com, create a new Google Sheet (any name).
2. Extensions → Apps Script. Delete the sample code, paste the whole `Code.gs`, Save.
3. Deploy → New deployment → gear → **Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**
   - Deploy → Authorize access → choose gromadchuka@gmail.com → Allow (Gmail + Sheets).
4. Copy the **Web app URL** (…/exec) and send it to Claude.

Then Claude sets API_URL in build_page.py, rebuilds, pushes — reservations happen on the site,
you get name+email by email, the guest gets a confirmation.

Add/remove gifts later: edit the **Items** sheet (new row = new gift; leave `id` blank; set `active`=no to hide).
Reservations appear in the **Reservations** sheet.
