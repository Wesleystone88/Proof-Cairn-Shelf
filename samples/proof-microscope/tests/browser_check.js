// Drive the page in headless Chrome (DevTools protocol, no packages; Node 22+).
//   node browser_check.js PAGE_FOLDER OUT_FOLDER [CHROME]
// Prints one JSON object: { checks: {name: true|false}, notes: {...} } and writes
// screenshots at 390 px and 1280 px widths into OUT_FOLDER.
"use strict";
const { spawn } = require("child_process");
const fs = require("fs"), path = require("path"), os = require("os");
const { pathToFileURL } = require("url");

const [page, out, chromeArg] = process.argv.slice(2);
const chrome = chromeArg || "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function main() {
  fs.mkdirSync(out, { recursive: true });
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "pcs-chrome-"));
  const proc = spawn(chrome, ["--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
    "--hide-scrollbars", "--remote-debugging-port=0", "--user-data-dir=" + profile, "about:blank"], { stdio: "ignore" });
  const checks = {}, notes = {};
  try {
    const portFile = path.join(profile, "DevToolsActivePort");
    for (let i = 0; i < 100 && !fs.existsSync(portFile); i++) await sleep(100);
    await sleep(200);
    const port = fs.readFileSync(portFile, "utf8").split("\n")[0].trim();
    let target;
    for (let i = 0; i < 50 && !target; i++) {
      target = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t => t.type === "page");
      if (!target) await sleep(100);
    }
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
    let id = 0; const waiting = new Map(), errors = [], requests = [];
    ws.onmessage = m => {
      const d = JSON.parse(m.data);
      if (d.id) { waiting.get(d.id)(d); waiting.delete(d.id); }
      else if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.text);
      else if (d.method === "Network.requestWillBeSent") requests.push(d.params.request.url);
    };
    const send = (method, params = {}) => new Promise(ok => { waiting.set(++id, ok); ws.send(JSON.stringify({ id, method, params })); });
    const run = async expr => {
      const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true });
      if (r.result.exceptionDetails) throw Error(r.result.exceptionDetails.exception.description);
      return r.result.result.value;
    };
    const key = async (name, code, vk, text) => {
      await send("Input.dispatchKeyEvent", { type: "keyDown", key: name, code, windowsVirtualKeyCode: vk, text });
      await send("Input.dispatchKeyEvent", { type: "keyUp", key: name, code, windowsVirtualKeyCode: vk });
      await sleep(150);
    };
    const size = (w, h) => send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 });
    const open = async folder => {
      await send("Page.navigate", { url: pathToFileURL(path.resolve(folder, "index.html")).href });
      await sleep(900);
    };
    const shot = async file => {
      const r = await send("Page.captureScreenshot", { format: "png" });
      fs.writeFileSync(path.join(out, file), Buffer.from(r.result.data, "base64"));
    };
    await send("Page.enable"); await send("Runtime.enable"); await send("Network.enable");

    // helpers that live in the page
    const view = `({nodes:[...document.querySelectorAll('#graph [data-node]')].map(b=>b.dataset.node).sort(),
                    edges:[...document.querySelectorAll('#connections [data-edge]')].map(b=>b.dataset.edge).sort()})`;
    const noSideScroll = "document.documentElement.scrollWidth <= window.innerWidth";

    await size(1280, 1200); await open(page);
    checks["loads without a script error"] = errors.length === 0;
    checks["shows the target"] = await run("document.getElementById('name').textContent") === "Ladder.odd_meets_gauss"
      && await run("document.getElementById('notice').textContent") === "";
    checks["translation panel says there is none"] = await run("document.body.textContent.includes('no checked translation yet')");
    checks["1280 px: no sideways scrolling"] = await run(noSideScroll);
    const drawn = await run("document.querySelectorAll('#graph svg path').length");
    const listed = await run("document.querySelectorAll('#connections [data-edge]').length");
    checks["one drawn line per listed use"] = drawn === listed && drawn > 0;
    notes.depth1 = { stones: (await run(view)).nodes.length, lines: drawn };
    checks["each declaration appears once"] = await run(
      "new Set([...document.querySelectorAll('#graph [data-node]')].map(b=>b.dataset.node)).size===document.querySelectorAll('#graph [data-node]').length");
    await shot("desktop-1280.png");
    notes.loadMs = Math.round(await run("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd"));

    // collapse a region and expand it again
    const before = await run(view);
    const dataBefore = await run("JSON.stringify(window.MICROSCOPE_DATA)");
    const picked = await run(`(()=>{const D=window.MICROSCOPE_DATA, v=D.views.find(v=>v.id===D.target);
      const g=D.groups.filter(g=>v.groups.includes(g.id)&&g.head!==D.target).sort((a,b)=>b.members.length-a.members.length)[0];
      const box=document.querySelector('[data-region="'+g.id+'"]'); box.open=true; box.querySelector('button').click();
      return {id:g.id, members:g.members.length, incident:g.incident_edges.length};})()`);
    await sleep(200);
    const stone = await run(`document.querySelectorAll('#graph [data-group="${picked.id}"]').length`);
    const inside = await run(`(()=>{const D=window.MICROSCOPE_DATA, g=D.groups.find(g=>g.id==='${picked.id}');
      return [...document.querySelectorAll('#graph [data-node]')].filter(b=>g.members.includes(b.dataset.node)).length;})()`);
    const ledger = await run(`document.querySelectorAll('[data-region="${picked.id}"] [data-edge]').length`);
    const labelled = await run(`document.querySelector('#graph [data-group="${picked.id}"]')?.textContent.includes('structural: dominator region (not a mathematical argument)')`);
    await shot("desktop-1280-region-collapsed.png");
    await run(`document.querySelector('[data-region="${picked.id}"] button').click()`); await sleep(200);
    checks["collapse: one stone, members hidden, every incident use still listed"] = stone === 1 && inside === 0 && ledger === picked.incident;
    checks["collapse: the stone carries the structural label"] = !!labelled;
    checks["expand restores the same view, data untouched"] = JSON.stringify(await run(view)) === JSON.stringify(before)
      && await run("JSON.stringify(window.MICROSCOPE_DATA)") === dataBefore;
    notes.region = picked;

    // keyboard only: open a dependency, expand it, come back by breadcrumb
    await run("document.querySelector('#graph [data-node]:not([aria-current=true])').focus()");
    const chosen = await run("document.activeElement.textContent");
    await key("Enter", "Enter", 13, "\r");
    checks["keyboard: Enter on a stone opens it"] = await run("document.getElementById('name').textContent") === chosen;
    await run("document.querySelector('#actions button').focus()"); await key("Enter", "Enter", 13, "\r");
    checks["keyboard: focus stays on the expand button after redraw"] = await run("document.activeElement.closest('#actions') !== null");
    await run("document.querySelector('#trail button').focus()"); await key("Enter", "Enter", 13, "\r");
    checks["keyboard: breadcrumb returns to the target"] = await run("document.getElementById('name').textContent") === "Ladder.odd_meets_gauss";

    // evidence that is not there is said to be missing
    await run(`(()=>{const d=document.getElementById('depth'); d.value=d.options[d.options.length-1].value; d.dispatchEvent(new Event('change'));
      [...document.querySelectorAll('#graph [data-node]')].find(b=>b.classList.contains('unexamined')).click();})()`);
    await sleep(200);
    notes.redrawFullDepthMs = Math.round(await run("(()=>{const t=performance.now(); document.getElementById('library').dispatchEvent(new Event('change')); return performance.now()-t;})()"));
    checks["a library declaration shows what is unavailable"] =
      await run("document.getElementById('statement').textContent") === "Unavailable"
      && await run("document.getElementById('summary').textContent.includes('Verification Unavailable')");
    notes.deepest = { stones: (await run(view)).nodes.length };
    checks["1280 px at full depth: no sideways scrolling"] = await run(noSideScroll);

    await size(390, 844); await open(page);
    checks["390 px: no sideways scrolling"] = await run(noSideScroll);
    await shot("phone-390.png");
    await run("document.getElementById('graph').scrollIntoView()"); await sleep(200);
    await shot("phone-390-graph.png");
    await run("document.getElementById('inspection').scrollIntoView()"); await sleep(200);
    await shot("phone-390-inspection.png");
    await run(`(()=>{document.getElementById('expr').open=true;})()`); await sleep(300);
    checks["390 px with proof moves and expressions open: no sideways scrolling"] = await run(noSideScroll);

    // a missing data script must say so and disable the controls
    const bare = fs.mkdtempSync(path.join(os.tmpdir(), "pcs-bare-"));
    for (const f of ["index.html", "microscope.css", "microscope.js"]) fs.copyFileSync(path.join(page, f), path.join(bare, f));
    await open(bare);
    checks["without data: says unavailable and disables controls"] =
      await run("document.getElementById('notice').textContent.startsWith('Microscope unavailable')")
      && await run("[...document.querySelectorAll('input,select,button')].every(c=>c.disabled)");
    checks["no request leaves the machine"] = requests.every(u => u.startsWith("file:") || u === "about:blank");
    notes.errors = errors;
    ws.close();
  } finally {
    proc.kill();
  }
  console.log(JSON.stringify({ checks, notes }, null, 1));
  process.exit(Object.values(checks).every(Boolean) ? 0 : 1);
}
main().catch(e => { console.error(String(e && e.stack || e)); process.exit(2); });
