from __future__ import annotations

import heapq
from collections import defaultdict
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Edge:
    station: str
    line: str


class RoutePlanner:
    def __init__(self, lines: list[dict[str, Any]]):
        self.lines = lines
        self.graph: dict[str, list[Edge]] = defaultdict(list)
        self.station_lines: dict[str, set[str]] = defaultdict(set)
        self._build_graph(lines)

    def _build_graph(self, lines: list[dict[str, Any]]) -> None:
        for line in lines:
            line_name = line["name"]
            stations = line["stations"]

            for station in stations:
                self.station_lines[station].add(line_name)

            for left, right in zip(stations, stations[1:]):
                self.graph[left].append(Edge(right, line_name))
                self.graph[right].append(Edge(left, line_name))

    def all_stations(self) -> list[str]:
        return sorted(self.station_lines.keys())

    def all_lines(self) -> list[dict[str, Any]]:
        return self.lines

    def find_route(self, start: str, end: str) -> dict[str, Any]:
        start = start.strip()
        end = end.strip()

        if start == end:
            raise ValueError("起点站和终点站不能相同")
        if start not in self.station_lines or end not in self.station_lines:
            raise ValueError("站点不存在")

        station_path, edge_lines = self._shortest_path(start, end)
        segments = self._build_segments(station_path, edge_lines)
        transfer_stations = [
            segments[index]["from"]
            for index in range(1, len(segments))
        ]
        station_count = len(station_path) - 1
        transfer_count = len(transfer_stations)

        return {
            "start": start,
            "end": end,
            "stations": station_path,
            "station_count": station_count,
            "transfer_count": transfer_count,
            "transfer_stations": transfer_stations,
            "estimated_minutes": station_count * 2 + transfer_count * 5,
            "segments": segments,
        }

    def _shortest_path(self, start: str, end: str) -> tuple[list[str], list[str]]:
        start_state = (start, "")
        queue: list[tuple[int, int, str, str]] = [(0, 0, start, "")]
        best: dict[tuple[str, str], tuple[int, int]] = {start_state: (0, 0)}
        previous: dict[tuple[str, str], tuple[tuple[str, str], str]] = {}

        while queue:
            stops, transfers, station, current_line = heapq.heappop(queue)
            state = (station, current_line)

            if best[state] != (stops, transfers):
                continue

            if station == end:
                return self._reconstruct_path(previous, state)

            for edge in self.graph[station]:
                extra_transfer = 1 if current_line and current_line != edge.line else 0
                next_cost = (stops + 1, transfers + extra_transfer)
                next_state = (edge.station, edge.line)

                if next_state not in best or next_cost < best[next_state]:
                    best[next_state] = next_cost
                    previous[next_state] = (state, edge.line)
                    heapq.heappush(queue, (next_cost[0], next_cost[1], edge.station, edge.line))

        raise ValueError("暂时找不到可达路线")

    def _reconstruct_path(
        self,
        previous: dict[tuple[str, str], tuple[tuple[str, str], str]],
        end_state: tuple[str, str],
    ) -> tuple[list[str], list[str]]:
        stations = [end_state[0]]
        edge_lines: list[str] = []
        state = end_state

        while state in previous:
            previous_state, edge_line = previous[state]
            edge_lines.append(edge_line)
            stations.append(previous_state[0])
            state = previous_state

        stations.reverse()
        edge_lines.reverse()
        return stations, edge_lines

    def _build_segments(self, station_path: list[str], edge_lines: list[str]) -> list[dict[str, Any]]:
        if not edge_lines:
            return []

        segments: list[dict[str, Any]] = []
        current_line = edge_lines[0]
        current_stations = [station_path[0], station_path[1]]

        for index, line in enumerate(edge_lines[1:], start=1):
            next_station = station_path[index + 1]
            if line == current_line:
                current_stations.append(next_station)
                continue

            segments.append(
                {
                    "line": current_line,
                    "from": current_stations[0],
                    "to": current_stations[-1],
                    "stations": current_stations,
                }
            )
            current_line = line
            current_stations = [station_path[index], next_station]

        segments.append(
            {
                "line": current_line,
                "from": current_stations[0],
                "to": current_stations[-1],
                "stations": current_stations,
            }
        )
        return segments
