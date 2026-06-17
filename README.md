# Discord Favorite GIF Downloader

Download the GIFs and other media saved in your Discord favorite GIF picker.

Confirmed working as of **June 16, 2026**.

## Features

- Extracts URLs from Discord's favorite GIF settings data.
- Downloads supported media from direct URLs, Discord CDN/external links, Tenor, and Imgur.
- Normalizes Tenor GIF URLs into direct `c.tenor.com` GIF links that are easier to reuse in Discord.
- Saves downloaded files by media type.
- Writes the resolved media URLs to local manifest files for later reference.

## Requirements

- Python 3.8 or newer
- Dependencies from `requirements.txt`

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

1. Open this project directory in a terminal.
2. Save your Discord favorite GIF data as `data.json` in the same directory as `main.py`.
3. Run the downloader:

```powershell
python main.py
```

Downloaded files are written to `downloaded/`.

## Output

Downloaded media is saved under `downloaded/` by type:

- `downloaded/gif/`
- `downloaded/img/`
- `downloaded/mp4/`
- `downloaded/webm/`

The script also writes URL reference files:

- `downloaded/media_urls.txt` - one resolved media URL per line
- `downloaded/download_manifest.json` - source URL, resolved media URL, saved file path, and content type for each downloaded file

`data.json`, `data.txt`, `downloaded/`, and `logs/` are ignored by git so personal Discord data and downloaded media are not published by accident.

## Getting Discord Favorite GIF Data

1. Open Discord in a browser.
2. Open your browser developer tools with `F12`.
3. Select the `Network` tab.
4. Refresh Discord with `Ctrl+R`.
5. Open the GIF picker and select the favorite GIFs tab.
6. In the network request list, find the settings response that contains a payload similar to:

```json
{
    "settings": "A LARGE CHUNK OF DATA SHOULD BE HERE"
}
```

7. Copy that JSON content into a file named `data.json` in this project directory.
8. Run `python main.py`.

## Testing

Run the included unit test:

```powershell
python -m unittest -v
```

## Attribution

This project is based on the Apache-2.0 licensed Discord Favorite GIF Downloader originally published at `womblee/discord-favorite-gif-downloader`.

This local copy was prepared from a downloaded source archive rather than a GitHub fork, so a newly published repository may not retain the original Git commit history. The original license is retained in `LICENSE`.
