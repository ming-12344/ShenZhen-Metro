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
        self.assertIn("estimated_fare", payload)

    def test_route_endpoint_validates_missing_params(self):
        response = self.client.get("/api/route?start=罗湖")

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())

    def test_map_page_renders(self):
        response = self.client.get("/map")

        self.assertEqual(response.status_code, 200)
        self.assertIn("线路图", response.get_data(as_text=True))

    def test_station_detail_page_renders_transfer_tags(self):
        response = self.client.get("/stations/老街")
        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("老街", html)
        self.assertIn("换乘站", html)

    def test_station_detail_api_returns_metadata(self):
        response = self.client.get("/api/stations/老街")
        payload = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertTrue(payload["is_transfer"])
        self.assertIn("lines", payload)


if __name__ == "__main__":
    unittest.main()
