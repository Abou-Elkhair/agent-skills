"""Build a standalone, replayable HTML preview for simple, trusted local SVGs."""
import argparse
from pathlib import Path
import re
import xml.etree.ElementTree as ET

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
TAGS = set("svg g path circle rect line polyline polygon ellipse title desc".split())
ATTRS = set(("id viewBox width height x y x1 x2 y1 y2 cx cy r rx ry d points "
             "fill fill-rule stroke stroke-width stroke-linecap stroke-linejoin "
             "opacity stroke-opacity fill-opacity transform pathLength").split())
FX = {
    "pop": [{"transform":"scale(0.65)", "opacity":0},{"transform":"scale(1)", "opacity":1}],
    "turn": [{"transform":"rotate(0deg)"},{"transform":"rotate(360deg)"}],
    "lift": [{"transform":"translateY(0)"},{"transform":"translateY(-6%)"},{"transform":"translateY(0)"}],
    "draw": [{"strokeDashoffset":"1"},{"strokeDashoffset":"0"}],
}


def prepare(raw, layer, effect, duration):
    if not 80 <= duration <= 10000 or effect not in FX:
        raise ValueError("Choose a supported effect and 80–10000 ms")
    if "<!" in raw:
        raise ValueError("Use plain SVG without declarations or comments")
    root = ET.fromstring(raw)
    if root.tag != "{"+NS+"}svg" or "viewBox" not in root.attrib:
        raise ValueError("Provide SVG with viewBox")
    ids = {}
    for node in root.iter():
        if node.tag not in {"{"+NS+"}"+t for t in TAGS} or set(node.attrib)-ATTRS:
            raise ValueError("Use simple local shapes and presentation attributes")
        for value in node.attrib.values():
            if re.search(r'url\s*\(|[\\<>]',value,re.I):
                raise ValueError("Unsupported resource or markup")
        name = node.get("id")
        if name is not None:
            if not re.fullmatch(r'[a-zA-Z][\w-]*',name) or name in ids:
                raise ValueError("Choose unique simple layer IDs")
            ids[name] = node
    if layer not in ids or ids[layer] is root:
        raise ValueError("Select a named shape or group")
    target = ids[layer]
    if effect == 'draw':
        if target.tag != "{"+NS+"}path":
            raise ValueError("Draw requires one stroked path")
        target.set("pathLength","1")
        target.set("stroke-dasharray","1")
        target.set("data-motion","draw")
    else:
        parent = next(p for p in root.iter() if target in list(p))
        wrapper = ET.Element("{"+NS+"}g",{"data-motion":effect})
        parent.insert(list(parent).index(target),wrapper)
        parent.remove(target)
        wrapper.append(target)
    return ET.tostring(root,encoding="unicode"), [(effect,FX[effect],duration,0)]


def page(svg, tracks):
    import json
    return '''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Motion preview</title>
<style>
body{margin:0;background:#edf3f7;color:#153349;font:16px system-ui;display:grid;min-height:100vh;place-items:center}
main{text-align:center;padding:2rem}figure{margin:0 auto 2rem;padding:3rem;background:white;border-radius:24px}
svg{width:min(38vw,160px);height:auto;display:block;overflow:visible}
[data-motion]{transform-box:fill-box;transform-origin:center}
button{background:#153349;color:white;font:inherit;padding:.7rem 1.4rem;border:0;border-radius:12px;cursor:pointer}
label{display:block;margin-top:1.25rem}button:focus-visible{outline:3px solid #08785f;outline-offset:4px}
</style><main><figure>''' + svg + '''</figure><button type="button">Replay</button>
<label><input type="checkbox"> Static preview</label>
<p role="status"></p></main><script>
const tracks=''' + json.dumps(tracks) + ''';
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const still=document.querySelector('input');
const statusLine=document.querySelector('[role=status]');
let running=[];
function play(){
  running.forEach(a=>a.cancel());
  running=[];
  const staticOnly=reduce.matches || still.checked || !Element.prototype.animate;
  statusLine.textContent=staticOnly?'Showing the final state.':'';
  if(staticOnly)return;
  for(const [name,frames,duration,delay] of tracks){
    const part=document.querySelector('[data-motion="'+name+'"]');
    running.push(part.animate(frames,{duration,delay,easing:'cubic-bezier(.2,.75,.25,1)',fill:'backwards'}));
  }
}
document.querySelector('button').onclick=play;
still.onchange=play;
reduce.addEventListener('change',play);
play();
</script></html>'''


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--layer",required=True)
    parser.add_argument("--effect",choices=FX,default="pop")
    parser.add_argument("--duration",type=int,default=320)
    args=parser.parse_args()
    if args.output.suffix.lower() != '.html':
        parser.error('Use an .html destination')
    try:
        html=page(*prepare(args.source.read_text(encoding="utf-8"),args.layer,args.effect,args.duration))
        with args.output.open("x",encoding="utf-8") as handle:
            handle.write(html)
    except (ValueError,OSError,ET.ParseError) as exc:
        parser.error(str(exc))
