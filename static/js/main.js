const form = document.querySelector("#route-form");
const result = document.querySelector("#result");

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#039;",
  }[char]));
}

function stationLink(station) {
  const safeStation = escapeHtml(station);
  return `<a href="/stations/${encodeURIComponent(station)}">${safeStation}</a>`;
}

function renderRoute(route) {
  const transfers = route.transfer_stations.length
    ? route.transfer_stations.map(stationLink).join("、")
    : "无需换乘";
  const segments = route.segments.map((segment) => `
    <div class="segment" style="--line-color: ${escapeHtml(segment.color)}">
      <h3><span class="line-pill" style="--line-color: ${escapeHtml(segment.color)}">${escapeHtml(segment.line)}</span>${stationLink(segment.from)} → ${stationLink(segment.to)}</h3>
      <p class="station-chain">${segment.stations.map(stationLink).join(" → ")}</p>
    </div>
  `).join("");

  result.classList.remove("hidden");
  result.innerHTML = `
    <h2>${escapeHtml(route.start)} → ${escapeHtml(route.end)}</h2>
    <div class="summary">
      <div><span>总站数</span><strong>${route.station_count}</strong></div>
      <div><span>换乘次数</span><strong>${route.transfer_count}</strong></div>
      <div><span>预计耗时</span><strong>${route.estimated_minutes} 分钟</strong></div>
      <div><span>估算票价</span><strong>${route.estimated_fare} 元</strong></div>
    </div>
    <p><strong>换乘站：</strong>${transfers}</p>
    ${segments}
  `;
}

function renderError(message) {
  result.classList.remove("hidden");
  result.innerHTML = `<p class="error">${escapeHtml(message)}</p>`;
}

if (form) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = form.querySelector("button");
    const formData = new FormData(form);
    const params = new URLSearchParams(formData);

    button.disabled = true;
    button.textContent = "查询中...";

    try {
      const response = await fetch(`/api/route?${params.toString()}`);
      const payload = await response.json();

      if (!response.ok) {
        renderError(payload.error || "查询失败，请稍后再试");
        return;
      }

      renderRoute(payload);
    } catch (error) {
      renderError("网络异常，请稍后再试");
    } finally {
      button.disabled = false;
      button.textContent = "查询路线";
    }
  });
}
