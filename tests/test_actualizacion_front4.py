import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
class T(unittest.TestCase):
    def test_digest(self):
        raw=(ROOT/"docs/actualizacion-data.js").read_text()
        d=json.loads(raw.removeprefix("window.ACTUALIZACION=").rstrip().rstrip(";"))
        self.assertIn("finance-analytics/market-refresh.html",d["finance"]["url"])
        self.assertIn("sports-analytics/actualizacion.html",d["sports"]["url"])
        page=(ROOT/"docs/actualizacion.html").read_text()
        self.assertIn("actualizacion-data.js",page)
        self.assertIn("CC BY",page)
if __name__=="__main__": unittest.main()
