<style>
.lp-wrap{max-width:1500px;margin:0 auto;padding:22px 28px 40px;display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:22px;align-items:start}
.lp-main{display:flex;flex-direction:column;gap:16px}
.lp-tools{display:flex;flex-wrap:wrap;gap:14px;align-items:center;padding:12px 16px}
.lp-seg{display:inline-flex;border:1px solid var(--line);border-radius:11px;overflow:hidden}
.lp-seg button{border:0;background:var(--card2);padding:9px 14px;cursor:pointer;display:flex;gap:8px;align-items:center}
.lp-seg button[aria-pressed=true]{background:var(--gold);color:var(--gold-ink);font-weight:700}
.lp-seg .pin{width:12px;height:12px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#d6aa3a 55%,#7a5512)}
.lp-seg .ring{width:12px;height:12px;border-radius:50%;border:3px solid #6fdc7a}
.lp-plates{display:flex;flex-direction:column;gap:10px}
.lp-plate{display:grid;grid-template-columns:64px 40px auto 40px 1fr;gap:12px;align-items:center;padding:12px 16px;border-radius:16px;
  background:linear-gradient(180deg,#3a352e,#24201b 55%,#1b1814);border:1px solid #4b443a;box-shadow:inset 0 1px 0 #ffffff14,0 6px 16px #0007;transition:box-shadow .2s,border-color .2s}
.lp-plate.aktiv{border-color:var(--gold);box-shadow:0 0 0 2px var(--gold),0 0 26px #d08a3c55}
.lp-plate.mit{border-color:#7a6a52}
.lp-no{font-family:var(--head);font-size:34px;color:var(--gold);text-align:center;line-height:1}
.lp-no small{display:block;font-family:inherit;font-size:11px;color:var(--muted);letter-spacing:.5px;margin-top:4px}
.lp-arrow{width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:#14110e;color:var(--muted);cursor:pointer;font-size:13px}
.lp-arrow:hover{color:var(--gold);border-color:var(--gold)}
.lp-holes{display:flex;gap:8px;padding:10px 12px;border-radius:12px;background:linear-gradient(180deg,#9b968c,#6f6a61);box-shadow:inset 0 2px 4px #0008}
.lp-hole{position:relative;width:52px;height:52px;border-radius:50%;border:0;cursor:pointer;background:radial-gradient(circle at 50% 45%,#050404 45%,#2a2620 62%,#bdb6aa 66%,#77716a 80%);display:flex;align-items:center;justify-content:center}
.lp-hole .n{position:absolute;top:-2px;left:50%;transform:translate(-50%,-100%);font-size:11px;color:#2a2520;font-weight:700}
.lp-hole:hover{filter:brightness(1.25)}
.lp-hole.ziel::after{content:"";position:absolute;inset:-4px;border-radius:50%;border:3px solid #6fdc7a;box-shadow:0 0 10px #6fdc7a88}
.lp-hole .stift{width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff6cf,#e0b04a 50%,#7a5512 85%);box-shadow:0 2px 6px #000c;transition:transform .2s}
.lp-hole.treffer .stift{background:radial-gradient(circle at 35% 30%,#eaffea,#6fdc7a 50%,#1f6b2a 85%)}
.lp-hole .geist{width:24px;height:24px;border-radius:50%;border:2px dashed #e0b04a88}
.lp-links{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
.lp-lk{width:38px;height:42px;border-radius:9px;border:1px solid var(--line);background:var(--card);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:18px;font-weight:800;line-height:1}
.lp-lk small{font-size:10px;font-weight:400;color:var(--muted);margin-bottom:2px}
.lp-lk.self{color:var(--muted);opacity:.35;font-size:13px;font-weight:400;cursor:default}
.lp-lk.same{background:#1c3350;border-color:#3d74b8;color:#9cc8ff}
.lp-lk.opposite{background:#4a1d1d;border-color:#b84a4a;color:#ffaaa0}
.lp-solve{height:52px;font-size:18px;padding:0 34px}
.lp-side{position:sticky;top:12px;display:flex;flex-direction:column;gap:16px}
.lp-sum{margin-top:8px;font-size:15px}.lp-sum b{font-size:22px;color:var(--gold)}
.lp-err{color:#ffb0a0;line-height:1.5}.ok{color:#8fe39a}
.lp-step{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px}
.lp-moves{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px;max-height:52vh;overflow:auto;counter-reset:mv}
.lp-moves li{display:flex;gap:10px;align-items:center;padding:9px 12px;border-radius:10px;background:var(--card2);cursor:pointer;counter-increment:mv}
.lp-moves li::before{content:counter(mv) ".";color:var(--muted);width:24px}
.lp-moves li.on{background:var(--gold);color:var(--gold-ink)}.lp-moves li.on::before{color:var(--gold-ink)}
.lp-moves li.done{opacity:.5}
.lp-moves .pl{font-weight:700;min-width:70px}.lp-moves .x{margin-left:auto;font-weight:800}
.lp-keys{display:flex;flex-wrap:wrap;gap:6px}
.lp-keys kbd{min-width:34px;height:34px;padding:0 8px;border-radius:8px;display:inline-flex;align-items:center;justify-content:center;font:700 15px ui-monospace,monospace;background:#2b2520;border:1px solid #5a4d3c;box-shadow:0 2px 0 #000}
.lp-keys kbd sup{font-size:10px;margin-left:2px;color:var(--gold)}
.lp-keys .k-R{background:#4a1d1d;border-color:#b84a4a}.lp-keys .k-W,.lp-keys .k-S{background:#1c3350;border-color:#3d74b8}
.lp-list{list-style:none;padding:0;margin:12px 0 0;display:flex;flex-direction:column;gap:6px}
.lp-list li{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:9px;background:var(--card2)}
.lp-list li small{color:var(--muted);margin-left:auto}
.lp-list .bsp{opacity:.8}
.lp-del{border:0;background:none;color:var(--muted);cursor:pointer}.lp-del:hover{color:#ff8a8a}
.lp-help summary{cursor:pointer}
.lp-helpgrid{display:grid;grid-template-columns:420px 1fr;gap:20px;margin-top:12px;line-height:1.55}
.lp-svg{width:100%;height:auto}
</style>
