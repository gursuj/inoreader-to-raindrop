Scripts for migrating from Inoreader to Raindrop
Currently, this only has a script for migrating saved / read later articles.

## Migrate read later
This will migrate saved articles into an "Inoreader" folder and preserve user-created tags and saved timestamps. **Currently, this doesn't preserve highlights and notes because I don't have Inoreader pro.** If you want to customize the script, check [Raindrop's import docs](https://help.raindrop.io/import#csv).
### Steps
- Go to [Inoreader export](https://www.inoreader.com/preferences/profile/import_export_backup) & use the `Download full account archive` option
- Extract the downloaded file, which includes a `starred.json` file
- Run `python starred-converter.py path/to/starred.json`, which creates a `saved_links.csv` file in the current directory.
- Go to [Raindrop import](https://app.raindrop.io/settings/import) & upload the csv file.
