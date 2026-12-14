// Drive rh.html in headless Chrome (DevTools protocol, no packages; Node 22+).
//   node chain_browser_check.js PAGE_FOLDER OUT_FOLDER [CHROME]
// Prints one JSON object: { checks: {name: true|false}, notes: {...} } and writes
// screenshots at 1280 px and 390 px widths into OUT_FOLDER.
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
      await send("Page.navigate", { url: pathToFileURL(path.resolve(folder, "rh.html")).href });
      await sleep(1200);
    };
    const shot = async file => {
      const r = await send("Page.captureScreenshot", { format: "png" });
      fs.writeFileSync(path.join(out, file), Buffer.from(r.result.data, "base64"));
    };
    await send("Page.enable"); await send("Runtime.enable"); await send("Network.enable");

    const noSideScroll = "document.documentElement.scrollWidth <= window.innerWidth";
    const text = id => run(`document.getElementById('${id}').textContent`);
    const title = i => run(`(()=>{const D=window.MICROSCOPE_DATA; return D.nodes.find(n=>n.id===D.page.walk[${i}]).captions.title;})()`);

    await size(1280, 1100); await open(page);
    checks["loads without a script error"] = errors.length === 0;
    checks["shows the theorem"] = await text("name") === "riemannHypothesis" && await text("notice") === "";
    checks["says how much of the proof is shown"] = /holds [\d,]+ of the [\d,]+ declarations/.test(await text("shown"));
    checks["1280 px: no sideways scrolling"] = await run(noSideScroll);
    const stones = await run("document.querySelectorAll('#graph [data-node]').length");
    const total = await run("window.MICROSCOPE_DATA.nodes.length");
    checks["the map opens with every declaration, once"] = stones === total && await run(
      "new Set([...document.querySelectorAll('#graph [data-node]')].map(b=>b.dataset.node)).size") === total;
    const drawn = await run("document.querySelectorAll('#graph svg path').length");
    const listed = await run("document.querySelectorAll('#connections [data-edge]').length");
    checks["one drawn line per listed use"] = drawn === listed && drawn > 0;
    notes.stones = stones; notes.lines = drawn;
    await shot("rh-desktop-top.png");

    // the walk, by keyboard
    const steps = await run("window.MICROSCOPE_DATA.page.walk.length");
    let walked = await run("document.querySelector('#walk .back').disabled");
    await run("document.querySelector('#walk .next').focus()");
    let focusKept = true;
    for (let i = 1; i < steps; i++) {
      await key("Enter", "Enter", 13, "\r");
      walked = walked && await text("name") === await title(i) && (await text("walk")).includes(`step ${i + 1} of ${steps}`);
      if (i < steps - 1) focusKept = focusKept && await run("document.activeElement.classList.contains('next')");
    }
    checks["Next walks the trunk to its end, one step at a time"] = walked && await run("document.querySelector('#walk .next').disabled");
    checks["keyboard: focus stays on Next after each step"] = focusKept;
    notes.steps = steps;

    // every declaration: its panel, its link and its captions
    const panels = await run(`(()=>{const D=window.MICROSCOPE_DATA, bad=[];
      for (const n of D.nodes) {
        document.querySelector('#graph [data-node="'+n.id+'"]').click();
        const c=n.captions, check=document.querySelector('#check a.check');
        const said=document.getElementById('restatements'), heads=[...said.querySelectorAll('h4')];
        if (document.getElementById('name').textContent!==c.title) bad.push(n.name+': title');
        if (!check || check.getAttribute('href')!==c.check_url || check.rel!=='noopener noreferrer') bad.push(n.name+': check link');
        if (heads.length!==c.restatements.length || heads.some(h=>h.textContent!=="Dot's restatement, reported by Dot, not yet rerun")) bad.push(n.name+': restatement heading');
        const reasons=[...said.querySelectorAll('.reason')];
        if (reasons.length!==c.restatements.filter(r=>r.codex_reason).length) bad.push(n.name+': reasons shown');
        c.restatements.filter(r=>r.codex_reason).forEach((r,i)=>{ const q=reasons[i]?.querySelector('q'), a=reasons[i]?.querySelector('a');
          if (!q || q.textContent!==r.codex_reason || !a || a.getAttribute('href')!==r.codex_url) bad.push(n.name+': reason text or link'); });
        const limits=[...said.querySelectorAll('.limit')], wanted=c.restatements.filter(r=>r.limit);
        if (limits.length!==wanted.length) bad.push(n.name+': limits shown');
        wanted.forEach((r,i)=>{ const hrefs=[...(limits[i]?.querySelectorAll('a')??[])].map(a=>a.getAttribute('href'));
          if (limits[i]?.querySelector('blockquote')?.textContent!==r.limit.text || hrefs[0]!==r.limit.source_url || hrefs[1]!==r.limit.review_url) bad.push(n.name+': limit text or links'); });
        if (!c.restatements.length && !said.textContent.includes('None for this declaration')) bad.push(n.name+': silent about none');
        const kinds=[...said.querySelectorAll('.quoted')];
        if (kinds.length!==c.restatements.length || kinds.some(k=>k.textContent!=='Quoted AI summary (technical; unverified)')) bad.push(n.name+': quoted-summary label');
        const copies=[...document.querySelectorAll('#labels .copy')], old=c.labels.filter(l=>l.copy);
        if (copies.length!==old.length || old.some((l,i)=>!copies[i].textContent.includes(l.copy.read.sha256) || !copies[i].textContent.includes(l.copy.again.sha256))) bad.push(n.name+': file copy note');
        const act=document.querySelector('#actions button').textContent;
        if (act!=='Show what this uses, on this map' && act!=='Collapse this branch') bad.push(n.name+': button '+act);
        if (document.getElementById('statement').textContent!==(n.statement??c.statement_note)) bad.push(n.name+': statement');
        if (document.querySelectorAll('#labels li').length!==c.labels.length) bad.push(n.name+': labels');
      }
      return bad;})()`);
    checks["every declaration shows its statement, link, labels and restatements"] = panels.length === 0;
    notes.panelProblems = panels;
    checks["nothing is coloured as checked"] = await run("document.querySelectorAll('#graph .checked').length") === 0;
    checks["links the pre-registrations and results"] = await run(
      "JSON.stringify([...document.querySelectorAll('#record a')].map(a=>a.getAttribute('href')))===JSON.stringify(window.MICROSCOPE_DATA.page.record.map(x=>x.url))");
    await run("document.querySelector('details > summary').parentElement.open=false");

    await open(page);
    await run("(()=>{for (let i=0;i<6;i++) document.querySelector('#walk .next').click(); window.scrollTo(0,0);})()");
    await sleep(300); await shot("rh-desktop-step7-walk.png");
    await run("document.getElementById('inspection').scrollIntoView()"); await sleep(300);
    await shot("rh-desktop-step7-captions.png");

    await size(390, 844); await open(page);
    checks["390 px: no sideways scrolling"] = await run(noSideScroll);
    await shot("rh-phone-top.png");
    await run("(()=>{for (let i=0;i<6;i++) document.querySelector('#walk .next').click();})()");
    await run("document.getElementById('walk').scrollIntoView()"); await sleep(300);
    await shot("rh-phone-walk.png");
    await run("document.getElementById('inspection').scrollIntoView()"); await sleep(300);
    await shot("rh-phone-captions.png");
    checks["390 px at step 7: no sideways scrolling"] = await run(noSideScroll);

    await send("Emulation.setScriptExecutionDisabled", { value: true });
    await open(page);
    checks["without JavaScript: says so, and no loading message"] = await run(
      "document.body.innerText.includes('This page needs JavaScript') && getComputedStyle(document.getElementById('notice')).display==='none'");
    await shot("rh-phone-no-javascript.png");
    await send("Emulation.setScriptExecutionDisabled", { value: false });

    const bare = fs.mkdtempSync(path.join(os.tmpdir(), "pcs-bare-"));
    for (const f of ["rh.html", "microscope.css", "microscope.js"]) fs.copyFileSync(path.join(page, f), path.join(bare, f));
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
