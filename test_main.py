import json
import os
import tempfile
import unittest
from pathlib import Path

import main


class ManifestTests(unittest.TestCase):
    def test_write_url_manifest_writes_unique_urls_and_json_records(self):
        records = [
            {
                "source_url": "https://tenor.com/view/example",
                "direct_url": "https://media.tenor.com/example.gif",
                "file_path": os.path.join("downloaded", "gif", "example.gif"),
                "content_type": "image/gif",
            },
            {
                "source_url": "https://tenor.com/view/example",
                "direct_url": "https://media.tenor.com/example.gif",
                "file_path": os.path.join("downloaded", "gif", "example_1.gif"),
                "content_type": "image/gif",
            },
            {
                "source_url": "https://i.imgur.com/example.jpg",
                "direct_url": "https://i.imgur.com/example.jpg",
                "file_path": os.path.join("downloaded", "img", "example.jpg"),
                "content_type": "image/jpeg",
            },
        ]

        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as temp_dir:
            try:
                os.chdir(temp_dir)
                main.write_url_manifest(records)

                url_list = Path(main.URL_LIST_PATH).read_text(encoding="utf-8").splitlines()
                manifest = json.loads(Path(main.MANIFEST_PATH).read_text(encoding="utf-8"))
            finally:
                os.chdir(original_cwd)

        self.assertEqual(
            url_list,
            [
                "https://i.imgur.com/example.jpg",
                "https://media.tenor.com/example.gif",
            ],
        )
        self.assertEqual(len(manifest), 3)
        self.assertEqual(manifest[0]["direct_url"], "https://i.imgur.com/example.jpg")


if __name__ == "__main__":
    unittest.main()
