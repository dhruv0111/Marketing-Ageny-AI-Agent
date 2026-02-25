import gspread
from oauth2client.service_account import ServiceAccountCredentials

def upload_to_google_sheet(data, sheet_name):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )

    client = gspread.authorize(creds)
    sheet = client.open(sheet_name).sheet1

    sheet.clear()
    sheet.append_row(list(data[0].keys()))

    for row in data:
        sheet.append_row(list(row.values()))
