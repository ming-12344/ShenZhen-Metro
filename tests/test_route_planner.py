import unittest

from services.route_planner import RoutePlanner


SAMPLE_LINES = [
    {
        "id": "line_1",
        "name": "1号线",
        "color": "#00A3E0",
        "stations": ["罗湖", "国贸", "老街", "大剧院", "科学馆"],
    },
    {
        "id": "line_3",
        "name": "3号线",
        "color": "#00A651",
        "stations": ["益田", "石厦", "购物公园", "福田", "少年宫", "老街"],
    },
]


class RoutePlannerTest(unittest.TestCase):
    def setUp(self):
        self.planner = RoutePlanner(SAMPLE_LINES)

    def test_finds_direct_route_on_single_line(self):
        route = self.planner.find_route("罗湖", "科学馆")

        self.assertEqual(route["start"], "罗湖")
        self.assertEqual(route["end"], "科学馆")
        self.assertEqual(route["stations"], ["罗湖", "国贸", "老街", "大剧院", "科学馆"])
        self.assertEqual(route["station_count"], 4)
        self.assertEqual(route["transfer_count"], 0)
        self.assertEqual(len(route["segments"]), 1)
        self.assertEqual(route["segments"][0]["line"], "1号线")

    def test_finds_route_with_transfer_segments(self):
        route = self.planner.find_route("科学馆", "少年宫")

        self.assertEqual(route["stations"], ["科学馆", "大剧院", "老街", "少年宫"])
        self.assertEqual(route["station_count"], 3)
        self.assertEqual(route["transfer_count"], 1)
        self.assertEqual([segment["line"] for segment in route["segments"]], ["1号线", "3号线"])
        self.assertEqual(route["transfer_stations"], ["老街"])

    def test_rejects_same_start_and_end_station(self):
        with self.assertRaisesRegex(ValueError, "起点站和终点站不能相同"):
            self.planner.find_route("罗湖", "罗湖")

    def test_rejects_unknown_station(self):
        with self.assertRaisesRegex(ValueError, "站点不存在"):
            self.planner.find_route("不存在", "罗湖")


if __name__ == "__main__":
    unittest.main()
