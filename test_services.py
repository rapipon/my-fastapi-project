import os
import tempfile
import unittest
from fastapi.testclient import TestClient

class ServicesTest(unittest.TestCase):
    def test_services(self):
        with tempfile.TemporaryDirectory() as folder:
            os.environ['DATA_DIR'] = folder
            from todo_app.main import app as todo
            from shorturl_app.main import app as short
            with TestClient(todo) as c:
                self.assertEqual(c.get('/docs').status_code, 200)
                r = c.post('/items', json={'title': 'Test'})
                self.assertEqual(r.status_code, 201)
                i = r.json()['id']
                self.assertEqual(c.get('/items').json()[0]['id'], i)
                self.assertEqual(c.put(f'/items/{i}', json={'title':'Updated','completed':True}).status_code, 200)
            with TestClient(todo) as c:
                self.assertTrue(c.get(f'/items/{i}').json()['completed'])
                self.assertEqual(c.delete(f'/items/{i}').status_code, 204)
                self.assertEqual(c.get(f'/items/{i}').status_code, 404)
            with TestClient(short) as c:
                self.assertEqual(c.get('/docs').status_code, 200)
                r = c.post('/shorten', json={'url':'https://example.com/'})
                self.assertEqual(r.status_code, 201)
                i = r.json()['short_id']
                self.assertEqual(c.post('/shorten', json={'url':'invalid'}).status_code, 422)
            with TestClient(short) as c:
                self.assertEqual(c.get(f'/stats/{i}').json()['full_url'], 'https://example.com/')
                r = c.get(f'/{i}', follow_redirects=False)
                self.assertEqual(r.status_code, 307)
                self.assertEqual(r.headers['location'], 'https://example.com/')
                self.assertEqual(c.get('/stats/missing').status_code, 404)
            os.environ.pop('DATA_DIR', None)

if __name__ == '__main__':
    unittest.main()
