"""Merge built static TTFs into the Worldly Neue VF.

Base (Neue VF, UPM 4000) wins name/codepoint conflicts. Other fonts are
scaled to 4000 upem, their new glyphs/cmap added, and their GSUB/GPOS
lookups transplanted (script/feature merged, lookup indices offset).
GPOS: only kern lookups are transplanted (mark lookups need GDEF classes
the base does not have for new glyphs; noted limitation).
"""
import copy
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem


def merge_ot(base_font, src_font, tag):
    """Transplant lookups from src_font's GSUB/GPOS into base_font."""
    if tag not in src_font:
        return
    src = src_font[tag].table
    if tag not in base_font:
        base_font[tag] = copy.deepcopy(src_font[tag])
        return
    base = base_font[tag].table
    off_lk = len(base.LookupList.Lookup)
    off_feat = len(base.FeatureList.FeatureRecord)
    # append lookups (deepcopy)
    for lk in src.LookupList.Lookup:
        base.LookupList.Lookup.append(copy.deepcopy(lk))
    # append features, offset lookup indices
    feat_index_map = {}
    for i, rec in enumerate(src.FeatureList.FeatureRecord):
        feat_index_map[i] = len(base.FeatureList.FeatureRecord)
        new = copy.deepcopy(rec)
        new.Feature.LookupListIndex = [x + off_lk for x in rec.Feature.LookupListIndex]
        base.FeatureList.FeatureRecord.append(new)
    # merge scripts
    base_scripts = {s.ScriptTag: s.Script for s in base.ScriptList.ScriptRecord}
    for srec in src.ScriptList.ScriptRecord:
        stag = srec.ScriptTag
        sscript = srec.Script
        if stag not in base_scripts:
            new_script = copy.deepcopy(sscript)
            # offset feature indices in default langsys + langsys records
            def _off(lsys):
                if lsys is not None:
                    lsys.FeatureIndex = [feat_index_map[x] for x in lsys.FeatureIndex]
            _off(new_script.DefaultLangSys)
            for lr in new_script.LangSysRecord:
                _off(lr.LangSys)
            rec = type(srec)()
            rec.ScriptTag = stag
            rec.Script = new_script
            base.ScriptList.ScriptRecord.append(rec)
            base_scripts[stag] = new_script
        else:
            bscript = base_scripts[stag]
            # append langsys records not present
            existing = {lr.LangSysTag for lr in bscript.LangSysRecord}
            for lr in sscript.LangSysRecord:
                if lr.LangSysTag not in existing:
                    new_lr = copy.deepcopy(lr)
                    new_lr.LangSys.FeatureIndex = [feat_index_map[x] for x in lr.LangSys.FeatureIndex]
                    bscript.LangSysRecord.append(new_lr)
            # default langsys: merge feature indices (dedupe by offset targets)
            if sscript.DefaultLangSys is not None and bscript.DefaultLangSys is not None:
                cur = list(bscript.DefaultLangSys.FeatureIndex)
                for x in sscript.DefaultLangSys.FeatureIndex:
                    if feat_index_map[x] not in cur:
                        cur.append(feat_index_map[x])
                bscript.DefaultLangSys.FeatureIndex = cur


def merge_fonts(base_path, other_paths, out_path):
    base = TTFont(base_path)
    _gvar = base["gvar"] if "gvar" in base else None  # decompile before glyphs grow
    order = list(base.getGlyphOrder())
    cmap = base.getBestCmap()
    glyf = base["glyf"]
    hmtx = base["hmtx"]
    for opath in other_paths:
        src = TTFont(opath)
        if src["head"].unitsPerEm != base["head"].unitsPerEm:
            scale_upem(src, base["head"].unitsPerEm)
        src_order = src.getGlyphOrder()
        added = []
        for name in src_order:
            if name not in order:
                order.append(name)
                added.append(name)
                glyf[name] = copy.deepcopy(src["glyf"][name])
                hmtx[name] = src["hmtx"][name]
        # cmap: add codepoints not already mapped, only for added glyphs
        scmap = src.getBestCmap()
        added_set = set(added)
        for cp, gname in scmap.items():
            if cp not in cmap and gname in added_set:
                cmap[cp] = gname
        # write cmap back into all cmap subtables formats 4/12 present
        for table in base["cmap"].tables:
            if table.format in (4, 12):
                table.cmap = {cp: cmap[cp] for cp in sorted(cmap) if cp <= 0xFFFF} if table.format == 4 else dict(cmap)
        # transplant GSUB + GPOS
        merge_ot(base, src, "GSUB")
        merge_ot(base, src, "GPOS")
        print(f"merged {opath}: +{len(added)} glyphs, cmap now {len(cmap)}")
    # ensure a format-12 cmap exists for non-BMP codepoints
    if not any(tb.format == 12 for tb in base["cmap"].tables):
        from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
        t12 = CmapSubtable.newSubtable(12)
        t12.platformID = 3
        t12.platEncID = 10
        t12.language = 0
        t12.cmap = {}
        base["cmap"].tables.append(t12)
    for table in base["cmap"].tables:
        if table.format == 12:
            table.cmap = dict(cmap)
    base.setGlyphOrder(order)
    base["maxp"].numGlyphs = len(order)
    if _gvar is not None:
        _gvar.glyphCount = len(order)
    base.save(out_path)
    print("saved", out_path, "glyphs", len(order), "cmap", len(cmap))
    return base


if __name__ == "__main__":
    import sys
    merge_fonts(sys.argv[1], sys.argv[2:-1], sys.argv[-1])
