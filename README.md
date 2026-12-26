# AGRINOVA CRM

> A desktop admin dashboard for managing AGRINOVA users stored in Google Sheets.

Administrators use this Tkinter app to register the users of the AGRINOVA system. Each record holds a name, a mobile number and a URL, and is kept in the `MetaData` worksheet of a Google spreadsheet.

## Features

- View all registered users in a table
- Add, update and delete users, matched by mobile number
- Google Sheets as the shared database
- Can be packaged as a Windows executable with PyInstaller

## Files

- `main.py` - the admin dashboard
- `test.py` - Google Sheets connection test
- `main.spec` - PyInstaller build configuration
- `readme` - install and packaging commands
- `planting.ico` - application icon
- `build/`, `dist/` - PyInstaller output

## Getting started

```bash
git clone https://github.com/DURKESH-KUMAR/AGRINOVA-CRM.git
cd AGRINOVA-CRM
```

1. Install the dependencies:
   ```bash
   pip install gspread oauth2client google-auth
   ```
2. Create a Google Cloud service account with the Sheets and Drive APIs enabled, and save its key as `credentials.json` next to `main.py`.
3. Create a spreadsheet with a `MetaData` worksheet whose columns are `Mobile`, `Url` and `Name`, share it with the service account, and set its URL in `main.py`.
4. Run the app:
   ```bash
   python main.py
   ```

> **Security:** `credentials.json` is a private key. Never commit it or bundle it into an executable you share.

## License

Released under the MIT License.

## Author

**Durkesh Kumar S** - [GitHub](https://github.com/DURKESH-KUMAR) | [LinkedIn](https://www.linkedin.com/in/durkeshkumar)
