"""Render the homepage directories, literature indexes and field guides from the catalog."""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->"
HOME_START = "<!-- BEGIN STUDY DIRECTORY -->"
HOME_END = "<!-- END STUDY DIRECTORY -->"
CROSS_FIELD = {"robotics", "agents"}


def index_by_id(records, label):
    lookup = {}
    for row in records:
        key = row["id"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in lookup:
            raise ValueError(f"Invalid or duplicate {label} ID: {key!r}")
        lookup[key] = row
    return lookup


def validate(catalog):
    date.fromisoformat(catalog["edition"])
    fields = index_by_id(catalog["fields"], "field")
    topics = {key: index_by_id(field["topics"], "topic") for key, field in fields.items()}
    for key, field_topics in topics.items():
        for topic in field_topics.values():
            if any(not topic.get("label", {}).get(lang, "").strip() for lang in ("en", "zh")):
                raise ValueError(f"{key}/{topic['id']}: missing bilingual subfield label")
    studies = index_by_id(catalog["studies"], "study")
    for key, study in studies.items():
        if study["field"] not in topics or study["topic"] not in topics[study["field"]]:
            raise ValueError(f"{key}: unknown field or topic")
        if set(study["related_fields"]) - fields.keys():
            raise ValueError(f"{key}: unknown related field")
        for url in [study["url"]] + ([study["correction_url"]] if "correction_url" in study else []):
            parsed = urlparse(url)
            if parsed.scheme != "https" or not parsed.netloc:
                raise ValueError(f"{key}: invalid source URL {url!r}")
        for column in ("contribution", "retained", "evidence"):
            if any(not study[column].get(lang, "").strip() for lang in ("en", "zh")):
                raise ValueError(f"{key}: missing bilingual {column}")
        if study["collection"] not in ("original", "addition"):
            raise ValueError(f"{key}: unknown collection")
    pairs = set()
    for edge in catalog["comparisons"]:
        pair = frozenset((edge["source"], edge["target"]))
        if len(pair) != 2 or not pair <= studies.keys() or pair in pairs:
            raise ValueError(f"Invalid or duplicate comparison: {sorted(pair)}")
        if any(not edge[k].get(lang) for k in ("theme", "reason") for lang in ("en", "zh")):
            raise ValueError(f"Missing comparison text: {sorted(pair)}")
        pairs.add(pair)
    return fields, studies


def by_year(studies):
    return sorted(studies, key=lambda s: (-s["year"], s["name"].casefold()))


def study_link(study, prefix="", current=None):
    page = "" if study["field"] == current else f"{prefix}{study['field']}.md"
    return f"[{study['name']}]({page}#study-{study['id']})"


TEXT = {
    "en": {
        "dir": "resources", "home": "README.md", "switch_index": "zh/atlas-index.md",
        "switch_field": "../zh/fields/", "other": "中文", "index": "ARBOR literature index",
        "companion": "Survey companion", "map": "Evidence by claim", "selected": "Selected readings",
        "data": "Downloadable catalog", "fields": "Field guides", "field": "Field guide",
        "studies": "Studies", "question": "Question", "find": "Find a study", "year": "Year",
        "record": "Study record", "publication": "Primary publication", "bibliography": "Manuscript bibliography",
        "atlas": "Interactive ARBOR", "all_fields": "All fields", "browse": "Browse by question",
        "paired": "Paired readings", "pair_count": "Read {n} study comparisons",
        "retained": "What carries forward.", "boundary": "Evidence boundary.",
        "compare": "Compare with", "related": "Related fields", "correction": "Author correction",
        "return": "Return to the full catalog", "section": "Survey §{section}, p. {page}",
        "page": "Survey, p. {page}",
        "numbers": "{n} studies · {f} branches · {c} paired readings · {first}–{last}",
        "intro": "Open a field guide to see what each study showed, what a later investigation could inherit, "
                 "and where the evidence stops. The paired readings bring two studies to the same scientific "
                 "question. Each pair includes the editors’ reason for reading them together.",
        "edition": "These records follow the **{date}** ARBOR project snapshot. The original atlas collection "
                   "supplied {original} studies and later atlas additions supplied {addition}. A study appears "
                   "under its primary field here. The paper’s References section has its own coverage.",
    },
    "zh": {
        "dir": "resources/zh", "home": "README.zh-CN.md", "switch_index": "../atlas-index.md",
        "switch_field": "../../fields/", "other": "English", "index": "ARBOR 研究索引",
        "companion": "综述导读", "map": "按证据主张阅读（英文）", "selected": "精选文献（英文）",
        "data": "下载双语数据", "fields": "分领域导读", "field": "领域", "studies": "研究数",
        "question": "阅读时可以追问", "find": "查找研究", "year": "年份", "record": "研究解读",
        "publication": "一手文献", "bibliography": "论文参考文献", "atlas": "交互式 ARBOR 图谱",
        "all_fields": "领域总览", "browse": "按问题浏览", "paired": "对照阅读", "pair_count": "查看 {n} 组研究对照",
        "retained": "可继承的成果。", "boundary": "证据边界。", "compare": "对照阅读", "related": "相关领域",
        "correction": "作者更正", "return": "返回研究索引", "section": "综述 §{section}，第 {page} 页",
        "page": "综述第 {page} 页",
        "numbers": "{n} 项研究 · {f} 个分支 · {c} 组对照 · {first}–{last} 年",
        "intro": "进入任一领域，可以查阅每项研究发现了什么、哪些成果能带入下一次研究，以及证据支持到什么范围。"
                 "每组对照都把两项研究放在同一个问题下，说明为什么值得一起读。",
        "edition": "本索引对应 **{date}** 的 ARBOR 项目快照。早期图谱从综述选入 {original} 项研究，后续扩充 {addition} 项。"
                   "每项研究在主领域下出现一次，论文参考文献区有独立的收录范围。",
    },
}


def source_link(study, words):
    link = f"[{study['title']}]({study['url']})"
    if "correction_url" in study:
        link += f" · [{words['correction']}]({study['correction_url']})"
    return link


def pair_anchor(edge):
    return f"compare-{edge['source']}-{edge['target']}"


def render_index(catalog, fields, groups, lang):
    w = TEXT[lang]
    root = "../" if lang == "en" else "../../"
    studies = catalog["studies"]
    collection = Counter(study["collection"] for study in studies)
    years = [study["year"] for study in studies]
    day = date.fromisoformat(catalog["edition"])
    date_label = (f"{day.day} {day:%B %Y}" if lang == "en"
                  else f"{day.year} 年 {day.month} 月 {day.day} 日")
    nav = [f"[{w['companion']}]({root}{w['home']})", f"[{w['map']}]({root}docs/evidence-map.md)",
           f"[{w['selected']}]({root}resources/README.md)", f"[{w['data']}]({root}data/catalog.json)",
           f"[{w['other']}]({w['switch_index']})"]
    numbers = w["numbers"].format(n=len(studies), f=len(fields), c=len(catalog["comparisons"]),
                                  first=min(years), last=max(years))
    lines = [
        MARKER, "", f"# {w['index']}", "", " · ".join(nav), "",
        f"**{numbers}**", "", w["intro"], "", f"## {w['fields']}", "",
        f"| {w['field']} | {w['studies']} | {w['question']} |", "| --- | ---: | --- |",
    ]
    for key, field in fields.items():
        lines.append(f"| [{field['name'][lang]}](fields/{key}.md) | {len(groups[key])} | {field['question'][lang]} |")
    edition = w["edition"].format(date=date_label, original=collection["original"], addition=collection["addition"])
    lines += ["", f"## {w['find']}", "",
              f"{edition} [{w['bibliography']}]({root}paper/references.bib) · "
              f"[{w['atlas']}](https://sciaporia.github.io/ai4science-atlas/)", ""]
    for key, field in fields.items():
        lines += [f"### {field['name'][lang]}", "", f"| {w['year']} | {w['record']} | {w['publication']} |",
                  "| ---: | --- | --- |"]
        for study in by_year(groups[key]):
            lines.append(f"| {study['year']} | {study_link(study, 'fields/')} | {source_link(study, w)} |")
        lines.append("")
    return "\n".join(lines)


def render_field(field, studies, all_studies, comparisons, fields, lang):
    w = TEXT[lang]
    root = "../../" if lang == "en" else "../../../"
    key = field["id"]
    fig = f"fields/{key}.png"
    if key == "agents":
        fig = "common-start.zh-CN.png" if lang == "zh" else "common-start.png"
    other_file = f"{w['switch_field']}{key}.md"
    survey_label = w["section"].format(section=field["survey_section"], page=field["survey_page"])
    links = [f"[{w['all_fields']}](../atlas-index.md)", f"[{w['map']}]({root}docs/evidence-map.md)",
             f"[{survey_label}]({root}paper/survey.pdf#page={field['survey_page']})", f"[{w['other']}]({other_file})"]
    # File each comparison on its first study's page. Both study cards link back to it.
    local_pairs = [edge for edge in comparisons if all_studies[edge["source"]]["field"] == key]
    paired = defaultdict(list)
    for edge in comparisons:
        left, right = (all_studies[edge[side]] for side in ("source", "target"))
        target = ("" if left["field"] == key else f"{left['field']}.md") + "#" + pair_anchor(edge)
        paired[left["id"]].append(f"[{right['name']}]({target})")
        paired[right["id"]].append(f"[{left['name']}]({target})")
    lines = [MARKER, "", f"# {field['name'][lang]}", "", " · ".join(links), "",
             f"**{field['question'][lang]}** {field['scope'][lang]}", "",
             f"| {w['browse']} | {w['studies']} |", "| --- | ---: |"]
    for topic in field["topics"]:
        count = sum(study["topic"] == topic["id"] for study in studies)
        lines.append(f"| [{topic['question'][lang]}](#topic-{topic['id']}) | {count} |")
    if local_pairs:
        pair_label = w["pair_count"].format(n=len(local_pairs))
        lines += ["", f"[{pair_label}](#paired-readings)"]
    lines += ["", f"![{field['figure_description'][lang]}]({root}assets/{fig})", ""]
    for topic in field["topics"]:
        lines += [f'<a name="topic-{topic["id"]}"></a>', "", f"## {topic['question'][lang]}", ""]
        group = by_year(s for s in studies if s["topic"] == topic["id"])
        for study in group:
            record = study["id"]
            lines += [
                f'<a name="study-{record}"></a>', "", f"### {study['name']}", "",
                f"{study['year']} · {source_link(study, w)} · [{w['other']}]({other_file}#study-{record})", "",
                study["contribution"][lang], "",
                f"- **{w['retained']}** {study['retained'][lang]}",
                f"- **{w['boundary']}** {study['evidence'][lang]}", "",
            ]
            routes = []
            separator = ", " if lang == "en" else "、"
            if paired[record]:
                routes.append(w["compare"] + " " + separator.join(paired[record]))
            if study.get("survey_page"):
                p = study["survey_page"]
                routes.append(f"[{w['page'].format(page=p)}]({root}paper/survey.pdf#page={p})")
            if study["related_fields"]:
                routes.append(w["related"] + " · " + separator.join(
                    f"[{fields[f]['name'][lang]}]({f}.md)" for f in study["related_fields"]))
            if routes:
                lines += [" · ".join(routes), ""]
    if local_pairs:
        if lang == "zh":
            lines += ['<a name="paired-readings"></a>', ""]
        lines += [f"## {w['paired']}", ""]
        for edge in local_pairs:
            left, right = (all_studies[edge[side]] for side in ("source", "target"))
            lines += [f'<a name="{pair_anchor(edge)}"></a>', "", f"### {edge['theme'][lang]}", "",
                      f"{study_link(left, current=key)} · {study_link(right, current=key)}", "",
                      edge["reason"][lang], ""]
    lines += [f"[{w['return']}](../atlas-index.md)", ""]
    return "\n".join(lines)


HOME_COPY = {
    "en": {
        "heading": "Literature by field and subfield",
        "intro": "The **{n} studies in the ARBOR catalog** are grouped by their primary field. "
                 "The first seven fields follow the scientific domains of the survey. "
                 "Two cross-disciplinary collections cover robotics and automated laboratories, and scientific agents. "
                 "The 7 December manuscript’s [242 references](paper/references.bib) also cover its foundations, methodology and research agenda.",
        "instructions": "Choose a subfield to jump to its papers. Each full title opens the primary source. "
                        "The short name opens our notes on what carried forward and how it was tested.",
        "field_head": "Field", "topic_head": "Subfields", "cross": "Cross-disciplinary",
        "count": "{n} studies", "guide": "Annotated field guide", "top": "Back to all fields",
        "paper": "Year, study and paper", "finding": "Contribution",
    },
    "zh": {
        "heading": "按领域与子方向查阅文献",
        "intro": "ARBOR 收录的 **{n} 项研究**在这里各按一个主领域列出。前七个领域对应综述讨论的七个学科，"
                 "另设“机器人与自动化实验室”和“科学智能体”两个跨学科分支。12 月 7 日版论文的[242 条参考文献](paper/references.bib)还涵盖理论基础、评估方法和研究议程。",
        "instructions": "点击子方向即可跳到对应论文。论文全名链接至原文，研究简称链接至中文解读，可查看研究保留了什么，以及作者怎样检验其价值。",
        "field_head": "领域", "topic_head": "子方向", "cross": "跨学科",
        "count": "{n} 项研究", "guide": "领域详解", "top": "返回领域总览",
        "paper": "年份、研究与论文", "finding": "主要贡献",
    },
}


def render_home_catalog(catalog, lang):
    w = HOME_COPY[lang]
    groups = defaultdict(list)
    for study in catalog["studies"]:
        groups[(study["field"], study["topic"])].append(study)
    lines = [
        '<a name="study-directory"></a>', "", f"## {w['heading']}", "",
        w["intro"].format(n=len(catalog["studies"])), "", w["instructions"], "",
        f"| {w['field_head']} | {w['topic_head']} |", "| --- | --- |",
    ]
    for field in catalog["fields"]:
        key = field["id"]
        field_link = f"[{field['name'][lang]}](#field-{key})"
        if key in CROSS_FIELD:
            field_link += f" · {w['cross']}"
        topics = " · ".join(
            f"[{topic['label'][lang]}](#subfield-{key}-{topic['id']})" for topic in field["topics"]
        )
        lines.append(f"| {field_link} | {topics} |")

    for field in catalog["fields"]:
        key = field["id"]
        guide = f"{TEXT[lang]['dir']}/fields/{key}.md"
        count = sum(len(groups[key, topic["id"]]) for topic in field["topics"])
        lines.extend([
            "", f'<a name="field-{key}"></a>', "", f"### {field['name'][lang]}", "",
            f"{w['count'].format(n=count)} · [{w['guide']}]({guide}) · [{w['top']}](#study-directory)",
        ])
        for topic in field["topics"]:
            group_id = topic["id"]
            lines.extend([
                "", f'<a name="subfield-{key}-{group_id}"></a>', "",
                f"#### {topic['label'][lang]}", "",
                f"| {w['paper']} | {w['finding']} |", "| --- | --- |",
            ])
            for study in by_year(groups[key, group_id]):
                anchor = f'<a name="paper-{study["id"]}"></a>'
                note = study_link(study, f"{TEXT[lang]['dir']}/fields/")
                title = source_link(study, TEXT[lang])
                citation = f"{anchor}{study['year']} · **{note}**<br>{title}"
                # A vertical bar in a title or note is literal text inside a Markdown table.
                citation = citation.replace("|", "\\|")
                finding = study["contribution"][lang].replace("|", "\\|")
                lines.append(f"| {citation} | {finding} |")
    return "\n".join(lines)


def replace_home_catalog(document, directory, filename):
    lines = document.splitlines(keepends=True)
    markers = [(i, line.rstrip("\r\n")) for i, line in enumerate(lines)
               if line.rstrip("\r\n") in (HOME_START, HOME_END)]
    if [marker for _, marker in markers] != [HOME_START, HOME_END]:
        raise ValueError(f"{filename}: expected one study directory enclosed by its start and end markers")
    start, end = markers[0][0], markers[1][0]
    return "".join(lines[:start + 1]) + "\n" + directory + "\n\n" + "".join(lines[end:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report generated pages that are missing or out of date")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
    fields, studies = validate(catalog)
    groups = defaultdict(list)
    for study in studies.values():
        groups[study["field"]].append(study)
    pages = {}
    for lang, words in TEXT.items():
        home = words["home"]
        document = (ROOT / home).read_text(encoding="utf-8")
        pages[home] = replace_home_catalog(document, render_home_catalog(catalog, lang), home)
        folder = words["dir"]
        pages[f"{folder}/atlas-index.md"] = render_index(catalog, fields, groups, lang)
        for key, field in fields.items():
            pages[f"{folder}/fields/{key}.md"] = render_field(field, groups[key], studies, catalog["comparisons"], fields, lang)

    changed = []
    for path, content in pages.items():
        dest = ROOT / path
        if dest.is_file() and dest.read_text(encoding="utf-8") == content:
            continue
        changed.append(path)
        if not args.check:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
    if args.check and changed:
        print("Rebuild the catalog with python3 scripts/build_catalog.py:", *changed, sep="\n", file=sys.stderr)
        return 1
    print(f"Catalog verified: {len(studies)} studies, {len(fields)} fields, {len(catalog['comparisons'])} comparisons.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
