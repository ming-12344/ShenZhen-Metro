import unittest

from app import app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/healthz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_stations_endpoint_returns_station_names(self):
        response = self.client.get("/api/stations")

        self.assertEqual(response.status_code, 200)
        self.assertIn("老街", response.get_json()["stations"])

    def test_route_endpoint_returns_route(self):
        response = self.client.get("/api/route?start=罗湖&end=少年宫")
        payload = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(payload["start"], "罗湖")
        self.assertEqual(payload["end"], "少年宫")
        self.assertGreater(payload["station_count"], 0)

    def test_route_endpoint_validates_missing_params(self):
        response = self.client.get("/api/route?start=罗湖")

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())


if __name__ == "__main__":
    unittest.main()
