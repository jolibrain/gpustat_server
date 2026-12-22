import json
import unittest
from unittest.mock import patch

from gpustat_server.__main__ import app, GPUStatCollection


class ServerTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.config = patch.dict(app.config, TESTING=True)
        self.config.start()
        self.addCleanup(self.config.stop)

    @patch.object(GPUStatCollection, 'new_query')
    def test_metrics_and_default(self, query):
        gpu = {'index': 0, 'utilization.gpu': 0, 'memory.used': 4}
        stats = {'hostname': 'host', 'query_time': 'now',
                 'gpus': [dict(gpu, processes=[{'username': 'private'}])]}
        query.return_value.jsonify.return_value = stats
        self.assertEqual(json.loads(self.client.get('/').data.decode()), stats)
        app.config['METRICS_ONLY'] = True
        self.assertEqual(json.loads(self.client.get('/').data.decode()),
                         {'query_time': 'now', 'gpus': [gpu]})

    @patch.object(GPUStatCollection, 'new_query')
    def test_peer(self, query):
        app.config['ALLOWED_SOURCES'] = ['192.0.2.1']
        response = self.client.get('/', headers={'X-Forwarded-For': '192.0.2.1'})
        self.assertEqual(response.status_code, 403)
        query.assert_not_called()
