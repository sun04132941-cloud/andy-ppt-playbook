"""PPTX 动画/切换注入：纯 OOXML，不改版面几何。

手法来源（只借鉴结构，自己实现）：
- ECMA-376 p:timing / p:transition 标准结构
- Morph: MS-PPTX p159:morph + mc:AlternateContent 回退 fade
  （与 PowerPoint/MEGGYSTUDIO 样例文件实测 XML 一致）
- presetID: fade=10, wipe=22, appear=1, fly=2, zoom=23
  (animEffect filter 家族 presetID 与 MsoAnimEffect 1-24 对应)

用法:
    from pptx_motion import add_animations, set_transition
    add_animations(slide, [
        {"spid": shape.shape_id, "effect": "fade", "trigger": "onClick", "dur": 700},
        {"spid": shape2.shape_id, "effect": "wipe", "trigger": "afterPrev", "dur": 600, "delay": 150},
    ])
    set_transition(slide, "fade", dur_ms=600)   # fade/push/wipe/morph/none

注意:
- CT_Slide 子元素顺序必须是 cSld -> clrMapOvr -> transition -> timing，
  顺序错 PowerPoint/WPS 会静默忽略甚至报损坏。本模块按序插入。
- Morph 需相邻两页有同名形状（名字加 !! 前缀强制配对），
  否则整页退化为淡入。WPS 对 Morph 的支持以实测为准。
- 动画只改变出现过程，终态与静态一致；不要用动画藏内容。
"""
from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
NS = {"p": P, "mc": MC, "p14": P14, "p159": P159}


def q(tag):
    prefix, local = tag.split(":")
    return f"{{{NS[prefix]}}}{local}"


def el(tag, parent=None, **attrs):
    e = etree.SubElement(parent, q(tag)) if parent is not None else etree.Element(q(tag), nsmap=NS)
    for k, v in attrs.items():
        e.set(k, str(v))
    return e


# effect -> (presetID, presetClass, presetSubtype, filter or None)
EFFECTS = {
    "appear": (1, "entr", 0, None),
    "fade": (10, "entr", 0, "fade"),
    "wipe": (22, "entr", 4, "wipe(fromBottom)"),
    "blinds": (3, "entr", 0, "blinds(horizontal)"),
    "dissolve": (9, "entr", 0, "dissolve"),
    "fadeOut": (10, "exit", 0, "fade"),
}

_id_counter = [100]


def _next_id():
    _id_counter[0] += 1
    return _id_counter[0]


def _set_visibility(parent, spid, visible=True):
    s = el("p:set", parent)
    bhvr = el("p:cBhvr", s)
    ctn = el("p:cTn", bhvr, id=_next_id(), dur=1, fill="hold")
    st = el("p:stCondLst", ctn)
    el("p:cond", st, delay=0)
    tgt = el("p:tgtEl", bhvr)
    el("p:spTgt", tgt, spid=spid)
    attr = el("p:attrNameLst", bhvr)
    a = el("p:attrName", attr)
    a.text = "style.visibility"
    to = el("p:to", s)
    sv = el("p:strVal", to, val="visible" if visible else "hidden")
    return s


def _effect_node(parent, spid, effect, dur):
    preset_id, preset_class, subtype, filt = EFFECTS[effect]
    par = el("p:par", parent)
    ctn = el("p:cTn", par, id=_next_id(), presetID=preset_id, presetClass=preset_class,
             presetSubtype=subtype, fill="hold", grpId=0, nodeType="withEffect")
    st = el("p:stCondLst", ctn)
    el("p:cond", st, delay=0)
    child = el("p:childTnLst", ctn)
    if filt is None:  # appear
        _set_visibility(child, spid, True)
    else:
        _set_visibility(child, spid, True)
        ae = el("p:animEffect", child, transition="in" if preset_class == "entr" else "out", filter=filt)
        bhvr = el("p:cBhvr", ae)
        ectn = el("p:cTn", bhvr, id=_next_id(), dur=dur)
        tgt = el("p:tgtEl", bhvr)
        el("p:spTgt", tgt, spid=spid)
    return par


def add_animations(slide, effects):
    """effects: list of dict(spid, effect, trigger=onClick|withPrev|afterPrev, dur, delay)
    第一组默认 onClick；withPrev 并入上一组同时播；afterPrev 上一组播完自动播。"""
    _id_counter[0] = 100
    sld = slide._element
    for old in sld.findall(q("p:timing")):
        sld.remove(old)
    timing = el("p:timing")
    tn_lst = el("p:tnLst", timing)
    root_par = el("p:par", tn_lst)
    root_ctn = el("p:cTn", root_par, id=1, dur="indefinite", restart="never", nodeType="tmRoot")
    root_child = el("p:childTnLst", root_ctn)
    seq = el("p:seq", root_child, concurrent=1, nextAc="seek")
    seq_ctn = el("p:cTn", seq, id=2, dur="indefinite", nodeType="mainSeq")
    seq_child = el("p:childTnLst", seq_ctn)
    prev = el("p:prevCondLst", seq)
    cond = el("p:cond", prev, delay="indefinite", evt="onClick")
    tgt = el("p:tgtEl", cond)
    el("p:sldTgt", tgt)
    nxt = el("p:nextCondLst", seq)
    cond = el("p:cond", nxt, delay="indefinite", evt="onClick")
    tgt = el("p:tgtEl", cond)
    el("p:sldTgt", tgt)

    # 分组：onClick/afterPrev 开新组，withPrev 并入当前组
    groups = []
    for e in effects:
        trig = e.get("trigger", "onClick")
        if trig == "withPrev" and groups:
            groups[-1][1].append(e)
        else:
            groups.append((trig, [e]))

    for trig, group in groups:
        gpar = el("p:par", seq_child)
        gctn = el("p:cTn", gpar, id=_next_id(), fill="hold")
        gst = el("p:stCondLst", gctn)
        if trig == "afterPrev":
            el("p:cond", gst, delay=group[0].get("delay", 0))
        else:
            c = el("p:cond", gst, delay="indefinite", evt="onClick")
            t = el("p:tgtEl", c)
            el("p:sldTgt", t)
        gchild = el("p:childTnLst", gctn)
        inner_par = el("p:par", gchild)
        ictn = el("p:cTn", inner_par, id=_next_id(), fill="hold")
        ist = el("p:stCondLst", ictn)
        el("p:cond", ist, delay=0)
        ichild = el("p:childTnLst", ictn)
        for e in group:
            _effect_node(ichild, e["spid"], e.get("effect", "fade"), e.get("dur", 700))

    _insert_in_order(sld, timing)
    return len(effects)


def _insert_in_order(sld, new_el):
    """CT_Slide 顺序: cSld, clrMapOvr, transition(或mc:AlternateContent), timing, extLst"""
    order = {q("p:cSld"): 0, q("p:clrMapOvr"): 1, q("p:transition"): 2,
             q("mc:AlternateContent"): 2, q("p:timing"): 3, q("p:extLst"): 4}
    new_rank = order[new_el.tag]
    for i, child in enumerate(sld):
        if order.get(child.tag, 99) > new_rank:
            sld.insert(i, new_el)
            return
    sld.append(new_el)


def set_transition(slide, kind="fade", dur_ms=600):
    """kind: fade/push/wipe/morph/none。morph 用 AlternateContent 包裹，回退 fade。"""
    sld = slide._element
    for tag in ("p:transition", "mc:AlternateContent"):
        for old in sld.findall(q(tag)):
            sld.remove(old)
    if kind == "none":
        return
    if kind == "morph":
        xml = (
            f'<mc:AlternateContent xmlns:mc="{MC}">'
            f'<mc:Choice xmlns:p159="{P159}" xmlns:p14="{P14}" Requires="p159">'
            f'<p:transition xmlns:p="{P}" spd="slow" p14:dur="{dur_ms}">'
            f'<p159:morph option="byObject"/></p:transition></mc:Choice>'
            f'<mc:Fallback><p:transition xmlns:p="{P}" spd="slow"><p:fade/></p:transition></mc:Fallback>'
            f'</mc:AlternateContent>'
        )
        _insert_in_order(sld, etree.fromstring(xml))
        return
    trans = el("p:transition", spd="med")
    trans.set(q("p14:dur"), str(dur_ms))
    if kind == "fade":
        el("p:fade", trans)
    elif kind == "push":
        el("p:push", trans, orient="horz")
    elif kind == "wipe":
        el("p:wipe", trans, orient="horz")
    else:
        raise ValueError(f"unknown transition {kind}")
    _insert_in_order(sld, trans)
