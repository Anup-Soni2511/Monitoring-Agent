async function refresh() {
  const host = document.getElementById("hostname").value;
  const res = await fetch(`http://127.0.0.1:8000/api/latest/?hostname=${host}`);
  const data = await res.json();
  debugger
  document.getElementById("tree").innerHTML = data.rows.map(
    p => `<li>${p.name} (${p.pid}) CPU:${p.cpu_percent}% MEM:${p.mem_percent}%</li>`
  ).join("");
}
