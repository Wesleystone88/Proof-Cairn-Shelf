/* Offline presentation only. Untested. All graph facts come from the local data script. */
(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const el = (tag, value) => {
    const node = document.createElement(tag);
    if (value != null) node.textContent = String(value);
    return node;
  };
  const missing = "Unavailable";
  const label = x => x == null ? missing : String(x);
  const groupLabel = "structural: dominator region (not a mathematical argument)";
  const data = window.MICROSCOPE_DATA;
  function requireFact(condition, message) { if (!condition) throw Error(message); }
  function index(rows) {
    const result = new Map();
    for (const row of rows) {
      requireFact(typeof row.id === "string" && row.id && !result.has(row.id), "Missing or duplicate identity");
      result.set(row.id, row);
    }
    return result;
  }
  function button(title, fn, box, cls) {
    const b = el("button", title);
    b.type = "button"; if (cls) b.className = cls;
    b.addEventListener("click", fn); box.append(b); return b;
  }
  function field(box, title, value) {
    const p = el("p"); p.append(el("strong", title + " "), document.createTextNode(label(value))); box.append(p);
  }
  function option(select, value, title) { const o = el("option", title); o.value = value; select.append(o); }
  function list(box, values, render) {
    if (values == null || !values.length) { box.append(el("p", values == null ? missing : "None")); return; }
    const ul = el("ul");
    for (const value of values) { const li = el("li"); render(li, value); ul.append(li); }
    box.append(ul);
  }
  try {
    requireFact(data && data.format === "pcs-microscope/0.1", "Missing or unsupported data file");
    const nodes = index(data.nodes), edges = index(data.edges), groups = index(data.groups);
    const receipts = index(data.receipts), views = index(data.views);
    const refs = (ids, map) => { for (const id of ids) requireFact(map.has(id), "Unknown reference " + id); };
    refs([data.target], views);
    const outgoing = new Map(Array.from(nodes.keys(), id => [id, []]));
    for (const e of edges.values()) {
      refs([e.from,e.to], nodes); refs(e.receipts ?? [], receipts);
      requireFact(e.kind === "uses", "Unknown edge kind");
      outgoing.get(e.from).push(e);
    }
    for (const n of nodes.values()) refs(n.receipts ?? [], receipts);
    for (const g of groups.values()) {
      refs([g.head,...g.members,...g.inputs,...g.outputs], nodes);
      requireFact(g.members.includes(g.head) && g.outputs.length === 1 && g.outputs[0] === g.head, "Invalid region exit");
    }
    for (const v of views.values()) {
      refs([v.id,...Object.keys(v.hops)], nodes); refs(v.groups, groups);
      for (const ids of Object.values(v.reading)) refs(ids ?? [], nodes);
      requireFact(v.hops[v.id] === 0, "Missing target at depth zero");
      for (const [id,r] of Object.entries(v.routes)) {
        if (r == null) continue;
        refs(r.nodes,nodes); refs(r.edges,edges);
        requireFact(r.nodes[0] === id && r.nodes.at(-1) === v.id && r.nodes.length === r.edges.length + 1, "Invalid route");
        r.edges.forEach((eid,i) => {
          const e=edges.get(eid);
          requireFact(e.from === r.nodes[i+1] && e.to === r.nodes[i], "Route disagrees with edge " + eid);
        });
      }
    }
    for (const n of nodes.values()) {
      for (const r of n.expression?.rows ?? []) if (r.declaration != null) refs([r.declaration],nodes);
    }
    // optional, for a chain of a large proof (DATA-CONTRACT.md): captions on nodes, and a walk
    const chain = data.page ?? null;
    if (chain) {
      refs(chain.walk, nodes);
      for (const [id,ids] of Object.entries(chain.sides)) refs([id,...ids], nodes);
      for (const n of nodes.values()) requireFact(n.captions, "A declaration without captions");
    }
    const name = id => nodes.get(id).captions?.title ?? nodes.get(id).name;
    let v, selected, history, branches, collapsed, highlight, step = 0;
    function choose(id, scroll=true) {
      if (history.at(-1) !== id) history.push(id);
      selected=id; highlight=false; $("expr").open=false;
      if (chain && chain.walk.includes(id)) step=chain.walk.indexOf(id);
      draw();
      if (scroll) $("inspection").focus();
    }
    function reset(id) {
      v=views.get(id); selected=id; history=[id]; branches=[]; collapsed=new Set(); highlight=false;
      $("target").value=id; $("search").value=""; $("library").checked=true; $("outside").checked=false;
      $("expr").open=false; $("depth").replaceChildren();
      const depths=[...new Set(Object.values(v.hops).filter(Number.isInteger))].sort((a,b)=>a-b);
      for (const d of depths) option($("depth"),d,d);
      step=0; $("depth").value=String(chain?depths.at(-1):depths.includes(1)?1:0); draw();
    }
    function openBranch(id) {
      const parents = branches.filter(path=>outgoing.get(path.at(-1)).some(e=>e.to===id) && !path.includes(id));
      if (!branches.some(path=>path.at(-1)===id)) {
        if (parents.length) for (const p of parents) branches.push([...p,id]);
        else branches.push([id]);
      }
      draw();
    }
    function closeBranch(id) {
      branches=branches.filter(path=>!path.includes(id)); draw();
    }
    function showMembers(box, ids) {
      list(box, ids, (li,id)=>button(name(id),()=>choose(id),li,"peg"));
    }
    function showReceipts(box, ids) {
      list(box,ids,(li,id)=>{
        const r=receipts.get(id); li.dataset.receipt=id;
        li.append(el("span","Export line " + label(r.line) + " · SHA-256 "),el("code",label(r.sha256)));
      });
    }
    function details(box,title) {
      const d=el("details"); d.append(el("summary",title)); box.append(d); return d;
    }
    function edgeRow(box,e,owner) {
      const row=details(box,name(e.from)+" → "+name(e.to)+" · "+label(e.via));
      row.dataset.edge=e.id; row.classList.add("edge");
      if (highlight && v.routes[selected]?.edges.includes(e.id)) row.classList.add("onroute");
      if (owner) field(row,"Displayed endpoints",owner(e.from)+" → "+owner(e.to));
      button(name(e.from),()=>choose(e.from),row,"peg"); button(name(e.to),()=>choose(e.to),row,"peg");
      field(row,"Dependency evidence",e.witness); showReceipts(row,e.receipts);
    }
    function regions(active) {
      const box=$("regions"); box.replaceChildren();
      if (!v.groups.length) box.append(el("p","No regions supplied."));
      for (const gid of v.groups) {
        const g=groups.get(gid), part=details(box,name(g.head)+" · "+groupLabel);
        part.className="group"; part.dataset.region=gid;
        part.open=active.has(gid);
        field(part,"Grouping method",groupLabel);
        button(collapsed.has(gid)?"Expand region":"Collapse to one stone",()=>{
          if (collapsed.has(gid)) collapsed.delete(gid);
          else {
            for (const other of collapsed)
              if (groups.get(other).members.some(id=>g.members.includes(id))) collapsed.delete(other);
            collapsed.add(gid);
          }
          part.open=true; draw();
        },part);
        for (const [heading,ids] of [["Members",g.members],["Outside dependencies",g.inputs],["Exported conclusions",g.outputs]]) {
          const d=details(part,heading); showMembers(d,ids);
        }
        const ledger=details(part,"All incident edges and receipts");
        for (const eid of g.incident_edges) edgeRow(ledger,edges.get(eid));
        for (const id of g.members) {
          const d=details(ledger,name(id)+" · declaration evidence"); showReceipts(d,nodes.get(id).receipts);
        }
      }
    }
    function expressions() {
      const box=$("expressions"); box.replaceChildren(); if (!$("expr").open) return;
      const n=nodes.get(selected), x=n.expression;
      if (n.origin!=="ladder" || !x) { box.append(el("p",missing)); return; }
      field(box,"Source line",n.source_line);
      box.append(el("pre",label(x.source))); field(box,"Kernel term",x.kernel_term);
      field(box,"Axioms",x.axioms==null?null:x.axioms.join(", ") || "None");
      list(box,x.moves,(li,m)=>{field(li,"Move at line "+label(m.line),m.move); li.append(el("pre",label(m.goal_before)));});
      field(box,"Statement roots",x.statement_roots?.join(", "));
      field(box,"Proof roots",x.proof_roots?.join(", "));
      list(box,x.rows,(li,r)=>{
        li.dataset.expr=r.id; field(li,"Expression "+r.id,r.kind); field(li,"Children",r.children.join(", ") || "None");
        field(li,"Referenced name",r.name); if (r.declaration!=null) button(name(r.declaration),()=>choose(r.declaration),li);
      });
    }
    // a link out, only ever to a secure web address
    function link(box, title, url, cls) {
      requireFact(new URL(url).protocol === "https:", "A link that is not secure");
      const a = el("a", title);
      a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer"; if (cls) a.className = cls;
      box.append(a); return a;
    }
    function walkPanel() {
      const box=$("walk"); box.replaceChildren();
      const here=chain.walk[step], next=chain.walk[step+1];
      box.append(el("h2","Walk the trunk: step " + (step+1) + " of " + chain.walk.length));
      const row=el("p"); row.className="buttons"; box.append(row);
      const back=button("Previous step",()=>choose(chain.walk[step-1],false),row,"back");
      const on=button("Next step",()=>choose(next,false),row,"next");
      button("Start at the top",()=>choose(chain.walk[0],false),row,"start");
      back.disabled=step===0; on.disabled=next===undefined;
      field(box,"This step:",name(here));
      if (selected!==here) field(box,"You are looking at:",name(selected) + " (not a trunk step)");
      if (next===undefined) box.append(el("p","The trunk stops here: no single declaration below holds half of what is left."));
      else {
        field(box,"Next:",name(next));
        const path=v.routes[next].nodes, between=path.slice(1,path.indexOf(here));
        if (!between.length) box.append(el("p",name(here) + " uses the next step directly."));
        else {
          const p=el("p"); p.append(el("span","The code gets there through: ")); box.append(p);
          for (const id of between.reverse()) button(name(id),()=>choose(id,false),p,"peg");
        }
      }
      const branches_=chain.sides[here] ?? [];
      if (branches_.length) {
        const p=el("p"); p.append(el("span","Side branches that hang from this step: ")); box.append(p);
        for (const id of branches_) button(name(id),()=>choose(id,false),p,"peg");
      }
    }
    function captions(n) {
      const c=n.captions;
      const sl=$("source-link"); sl.replaceChildren();
      if (c.source_url) link(sl, c.lines ? "Open lines " + c.lines[0] + " to " + c.lines[1] + " in the source" : "Open the file it is declared in", c.source_url);
      if (c.scope_note) sl.append(el("p","This statement uses variables declared earlier in its file. They are not copied here."));
      const ck=$("check"); ck.replaceChildren();
      link(ck,"Check this step",c.check_url,"check");
      ck.append(el("p","Opens a new GitHub issue filled with this declaration's name, the pinned commit and " +
        (c.check_has_statement ? "its statement." : "a link to its source.") + " It needs a GitHub account."));
      const lb=$("labels"); lb.replaceChildren();
      list(lb,c.labels,(li,m)=>{
        li.append(el("q",m.label), el("span"," in "));
        link(li,m.source,m.url);
        if (!m.found_at_pin) li.append(el("span"," (these words were not found at the link)"));
        if (m.copy) {
          const c_=m.copy, p=el("div"); p.className="copy";
          p.append(el("span","This link has no fixed version, and the file changed after it was read, so it may open " +
            "the wrong page. The words were on page " + c_.page + " of the copy of " + c_.read.date +
            ", and are on page " + c_.page_again + " of the copy of " + c_.again.date + "."));
          const d=details(p,"The two files");
          for (const f of [c_.read,c_.again]) {
            const line=el("p",f.date + ": " + f.pages + " pages, SHA-256 "); line.append(el("code",f.sha256)); d.append(line);
          }
          li.append(p);
        }
      });
      const rs=$("restatements"); rs.replaceChildren();
      if (!c.restatements.length) rs.append(el("p","None for this declaration."));
      for (const r of c.restatements) {
        const part=el("div"); part.className="restatement"; rs.append(part);
        part.append(el("h4",r.heading));
        const kind=el("p","Quoted AI summary (technical; unverified)"); kind.className="quoted"; part.append(kind);
        const from=el("p"); link(from,r.from,r.from_url); part.append(from);
        part.append(el("pre",r.text));
        field(part,"Codex's verdict (an AI comparing by reading; not a check):", r.codex ?? "none");
        if (r.codex_reason) {
          const why=el("p"); why.className="reason";
          why.append(el("span","Codex's words: "), el("q",r.codex_reason), el("span"," "));
          link(why,"Read the review",r.codex_url);
          part.append(why);
        }
        if (r.limit) {
          const lim=el("div"); lim.className="limit";
          lim.append(el("h5","A limit of this summary"), el("p",r.limit.by + ":"), el("blockquote",r.limit.text));
          const more=el("p"); link(more,"The Lean lines it points to",r.limit.source_url);
          more.append(el("span"," · ")); link(more,"Read the review",r.limit.review_url);
          lim.append(more); part.append(lim);
        }
        if (r.codex === "matches with a difference")
          part.append(el("p","Something is left out or changed. Go by the Lean statement above."));
      }
    }
    let lines=[];
    function drawLines() {
      const graph=$("graph"); graph.querySelector("svg")?.remove();
      const NS="http://www.w3.org/2000/svg", svg=document.createElementNS(NS,"svg"), box=graph.getBoundingClientRect();
      svg.setAttribute("aria-hidden","true"); svg.setAttribute("width",box.width); svg.setAttribute("height",box.height);
      for (const l of [...lines].sort((a,b)=>a.route-b.route)) {
        const a=graph.querySelector(l.from)?.getBoundingClientRect(), b=graph.querySelector(l.to)?.getBoundingClientRect();
        if (!a || !b) continue;
        const down=b.top>a.top+4;
        const x1=a.left+a.width/2-box.left, y1=(down?a.bottom:a.top)-box.top;
        const x2=b.left+b.width/2-box.left, y2=b.top-box.top, bend=down?Math.max(12,(y2-y1)/2):22;
        const path=document.createElementNS(NS,"path");
        path.setAttribute("d",`M${x1} ${y1} C${x1} ${y1+(down?bend:-bend)} ${x2} ${y2-bend} ${x2} ${y2}`);
        path.setAttribute("class",l.route?"line onroute-line":"line");
        const dot=document.createElementNS(NS,"circle");
        dot.setAttribute("cx",x2); dot.setAttribute("cy",y2); dot.setAttribute("r",3);
        dot.setAttribute("class",l.route?"tip onroute-line":"tip");
        svg.append(path,dot);
      }
      graph.prepend(svg);
    }
    window.addEventListener("resize",()=>{ if (data) drawLines(); });
    const keys=["node","group","edge"];
    function focusMark() {
      const a=document.activeElement, box=a?.closest("#walk,#graph,#connections,#regions,#trail,#actions,#route,#reading");
      if (!box || a.tagName!=="BUTTON") return null;
      return {box:box.id, key:keys.find(k=>a.dataset[k]), value:a.dataset[keys.find(k=>a.dataset[k])],
              region:a.closest("[data-region]")?.dataset.region, text:a.textContent};
    }
    function restoreFocus(m) {
      if (!m) return;
      const box=$(m.box), all=[...box.querySelectorAll("button")];
      const hit=(m.key && all.find(b=>b.dataset[m.key]===m.value))
        || (m.region && box.querySelector(`[data-region="${m.region}"] button`))
        || all.find(b=>b.textContent===m.text) || (m.box==="actions"||m.box==="route"?all[0]:null);
      hit?.focus({preventScroll:true});
    }
    function draw() {
      const mark=focusMark();
      const active=new Set([...$("regions").querySelectorAll("details[data-region][open]")].map(d=>d.dataset.region));
      const n=nodes.get(selected), route=v.routes[selected], depth=Number($("depth").value);
      const expanded=new Set(branches.map(p=>p.at(-1)));
      const query=$("search").value.trim().toLowerCase(), visible=new Set();
      const add=id=>{
        const node=nodes.get(id);
        if ((!$("library").checked && node.origin==="library") || (v.hops[id]===null && !$("outside").checked)) return;
        visible.add(id);
      };
      for (const [id,h] of Object.entries(v.hops)) {
        if ((Number.isInteger(h)&&h<=depth) || (h===null&&$("outside").checked) || (query && name(id).toLowerCase().includes(query))) add(id);
      }
      for (const id of expanded) { add(id); for (const e of outgoing.get(id)) add(e.to); }
      if (highlight && route) for (const id of route.nodes) add(id);
      add(selected);
      for (const gid of collapsed) add(groups.get(gid).head);   // a collapsed region always shows its stone
      if (query) for (const id of visible) if (!name(id).toLowerCase().includes(query)) visible.delete(id);
      const owner=new Map();
      for (const gid of collapsed) for (const id of groups.get(gid).members) owner.set(id,gid);
      const graph=$("graph"); graph.replaceChildren(); const shown=new Set();
      const layers=new Map();
      const layerOf=id=>{ const h=v.hops[owner.has(id)?groups.get(owner.get(id)).head:id]; return Number.isInteger(h)?h:Infinity; };
      const ordered=[...visible].sort((a,b)=>layerOf(a)-layerOf(b)||name(a).localeCompare(name(b)));
      for (const id of ordered) {
        const gid=owner.get(id);
        if (gid && shown.has(gid)) continue;
        if (gid) shown.add(gid);
        const depthOf=layerOf(id);
        if (!layers.has(depthOf)) {
          const row=el("div"); row.className="layer";
          row.append(el("small",depthOf===0?(chain?"The theorem":"Target"):depthOf===Infinity?"Outside the target's reach":
            chain?depthOf+(depthOf===1?" use":" uses")+" below the theorem":depthOf+(depthOf===1?" hop":" hops")+" below the target"));
          graph.append(row); layers.set(depthOf,row);
        }
        const b=button(gid?name(groups.get(gid).head)+" · "+groupLabel:name(id),()=>{
          if (!gid) return choose(id);
          const p=[...$("regions").querySelectorAll("[data-region]")].find(d=>d.dataset.region===gid);
          p.open=true; p.querySelector("summary").focus();
        },layers.get(depthOf),"peg");
        if (gid) b.dataset.group=gid; else b.dataset.node=id;
        b.classList.add(gid?"structural":chain?nodes.get(id).captions.role:nodes.get(id).status==null?"unexamined":"checked");
        b.setAttribute("aria-current",String(gid?owner.get(selected)===gid:id===selected));
        if (highlight && route?.nodes.some(k=>gid?owner.get(k)===gid:k===id)) b.classList.add("onroute");
      }
      if (!visible.size) graph.append(el("p","No declarations match the current view."));
      const cb=$("connections"); cb.replaceChildren();
      const display=id=>owner.has(id)?name(groups.get(owner.get(id)).head)+" (region)":name(id);
      for (const id of visible) for (const e of outgoing.get(id)) {
        if (!visible.has(e.to) || (owner.has(id) && owner.get(id)===owner.get(e.to))) continue;
        edgeRow(cb,e,owner.size?display:null);
      }
      if (!cb.childElementCount) cb.append(el("p","No connections in this view."));
      lines=[];
      const stone=id=>owner.has(id)?`[data-group="${owner.get(id)}"]`:`[data-node="${id}"]`;
      const onRoute=new Set(highlight&&route?route.edges:[]);
      for (const id of visible) for (const e of outgoing.get(id)) {
        if (!visible.has(e.to) || (owner.has(id) && owner.get(id)===owner.get(e.to))) continue;
        lines.push({from:stone(e.from),to:stone(e.to),route:onRoute.has(e.id)});
      }
      drawLines();
      regions(active);
      const trail=$("trail"); trail.replaceChildren();
      history.forEach((id,i)=>button(name(id),()=>{history=history.slice(0,i+1);choose(id);},trail));
      $("name").textContent=name(selected); $("name").dataset.node=selected;
      $("statement").textContent=chain?n.statement??n.captions.statement_note:label(n.statement);
      const summary=$("summary"); summary.replaceChildren();
      if (chain) {
        const c=n.captions;
        field(summary,"What it is here:", c.role==="trunk" ? "step " + (chain.walk.indexOf(selected)+1) + " of the trunk"
          : c.role==="side" ? "the head of a side branch" : "a declaration in between, on a shortest route");
        field(summary,"Kind:",n.kind==="thm"?"theorem":n.kind);
        if (c.region!=null) field(summary,"Region:",c.region.toLocaleString("en-US") +
          " declarations, counting this one, are reached only through it (a count of the graph, not of mathematical steps)");
        field(summary,"Full name:",n.name); field(summary,"Module:",c.module);
        captions(n); walkPanel();
      } else {
        field(summary,"Kind",n.kind); field(summary,"Origin",n.origin);
        field(summary,"Notation",n.notation); field(summary,"Verification",n.status);
        summary.lastElementChild.className=n.status==null?"verification unexamined":"verification checked";
        field(summary,"Reachability",v.hops[selected]===null?"Outside target reach":Number.isInteger(v.hops[selected])?"Reached":"Unavailable");
        field(summary,"Reachable declarations excluding the target",v.reached_excluding_target);
        field(summary,"Ladder theorems required, excluding target",v.required_ladder_theorems);
        field(summary,"Other ladder theorems outside reach",v.unreached_ladder_theorems);
        field(summary,"Theorems in the source file",data.source.theorems);
        field(summary,"Proof moves in the source file",data.source.moves);
      }
      const actions=$("actions"); actions.replaceChildren();
      if (expanded.has(selected)) button("Collapse this branch",()=>closeBranch(selected),actions);
      else button(chain?"Show what this uses, on this map":"Expand direct dependencies",()=>openBranch(selected),actions);
      const rb=$("route"); rb.replaceChildren();
      if (!route) rb.textContent=missing;
      else {
        const b=button(highlight?"Clear route highlight":"Highlight route",()=>{highlight=!highlight;draw();},rb);
        b.setAttribute("aria-pressed",String(highlight));
        route.nodes.forEach((id,i)=>{
          button(name(id),()=>choose(id),rb,"peg");
          if (i<route.edges.length) rb.append(el("span"," → "+label(edges.get(route.edges[i]).via)+" → "));
        });
        field(rb,"Folded route",route.folded?.join(" → "));
      }
      const reading=$("reading"); reading.replaceChildren(); showMembers(reading,v.reading[selected]??null);
      const ev=$("evidence"); ev.replaceChildren();
      field(ev,"Export SHA-256",data.source.export_fingerprint); field(ev,"Index SHA-256",data.source.index_fingerprint);
      field(ev,"Tool SHA-256",data.source.tool_fingerprint);
      if (!chain) field(ev,"Ladder source SHA-256",data.source.ladder_sha256);
      field(ev,"Lean version",data.source.lean_version); field(ev,"Exporter",data.source.exporter);
      if (!chain) {
        field(ev,"Checker result",n.status);
        field(ev,"Byte offset and length","Unavailable (not in version 0.1 data)");
        field(ev,"Page fingerprint","Unavailable (the ladder export has no shelf pages)");
        field(ev,"Dependency receipt","Unavailable (no checker receipt; each use's export lines are under Dependencies)");
      }
      showReceipts(ev,n.receipts); expressions();
      restoreFocus(mark);
    }
    for (const g of groups.values()) refs(g.incident_edges,edges);
    for (const view of views.values()) option($("target"),view.id,name(view.id));
    $("target").onchange=()=>reset($("target").value); $("reset").onclick=()=>reset(v.id);
    for (const id of ["library","outside","depth"]) $(id).onchange=draw;
    $("search").oninput=draw; $("expr").ontoggle=expressions;
    if (chain) {
      $("shown").textContent="This page holds " + nodes.size.toLocaleString("en-US") + " of the " +
        (views.get(data.target).reached_excluding_target+1).toLocaleString("en-US") + " declarations the theorem reaches.";
      list($("links"),chain.links,(li,x)=>link(li,x.text,x.url));
      list($("record"),chain.record,(li,x)=>link(li,x.text,x.url));
    }
    reset(data.target); $("notice").textContent=data.fake?"FAKE: layout only":"";
  } catch (e) {
    $("notice").textContent="Microscope unavailable. "+e.message;
    for (const control of document.querySelectorAll("button,input,select")) control.disabled=true;
  }
})();
