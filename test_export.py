import json
import unittest
from io import StringIO

from export import read_config


class ExportTests(unittest.TestCase):
    def test_supplied_config(self):
        data = read_config("config.xml")
        subdomains = json.loads(data["subdomains"])

        self.assertEqual(len(subdomains), 38)
        self.assertEqual(subdomains[0], "http://secureline.tools.avast.com")
        self.assertEqual(len(data), 47)
        self.assertEqual(data["cookie:dlp-avast:amazon"], "mmm_amz_dlp_777_ppc_m")

        # capital M as supplied in config.xml
        self.assertEqual(data["cookie:dlp-avg:filehippo"], "Mmm_fhp_dlp_779_ppc_m")

    def test_single_subdomain_and_leading_zeros(self):
        xml = StringIO("""
            <config>
                <subdomains><subdomain>https://example.com</subdomain></subdomains>
                <cookies><cookie name="id" host="example">0012</cookie></cookies>
            </config>
        """)
        data = read_config(xml)

        self.assertEqual(json.loads(data["subdomains"]), ["https://example.com"])
        self.assertEqual(data["cookie:id:example"], "0012")
