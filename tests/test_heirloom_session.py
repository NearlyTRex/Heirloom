import unittest

import requests

from heirloom.heirloom import USER_AGENT, Heirloom


class SessionTest(unittest.TestCase):
    def test_requests_identify_heirloom_instead_of_the_requests_library(self):
        heirloom = Heirloom('player@example.invalid', 'secret', '/tmp/heirloom-test-games')

        request = heirloom._session.prepare_request(
            requests.Request('GET', heirloom._login_url, headers=heirloom._headers))

        self.assertEqual(request.headers['User-Agent'], USER_AGENT)
        self.assertNotIn('python-requests', request.headers['User-Agent'])


if __name__ == '__main__':
    unittest.main()
