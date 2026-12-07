# Working with the literature catalog

[Download the catalog](catalog.json) · [Browse in English](../resources/atlas-index.md) · [中文目录](../resources/zh/atlas-index.md) · [Companion overview](../README.md)

The JSON file supplies the field and subfield tables in the [English](../README.md#study-directory) and [Chinese](../README.zh-CN.md#study-directory) READMEs as well as the detailed field guides. It describes the 7 December 2026 ARBOR collection, including research beyond the manuscript’s references. Stable study IDs let readers join the bilingual annotations, primary links and editorial comparisons. The printed article has its own [BibTeX reference library](../paper/references.bib).

| Collection | What a record represents | Fields useful for analysis |
| --- | --- | --- |
| `studies` | A study in its primary branch. One ID follows it across field views. | `url` points to the primary source. `contribution`, `retained` and `evidence` give English and Chinese accounts of the outcome, inherited object and scope of inference. `related_fields` can contain other branches. |
| `comparisons` | An editorial reason to read two studies together. Either endpoint can be the starting point. | `source` and `target` are study IDs. `theme` and `reason` explain the shared question and what differs. A citation or technical inheritance requires separate evidence. |
| `fields` | One of seven scientific domains or two cross-disciplinary branches. | Stable IDs, research questions, reading groups and manuscript pointers organize the guides. For a test across domains, start with the [five-claim evidence map](../docs/evidence-map.md). |

## Follow a study and its comparisons

Run the example from the repository root with Python 3. It prints what the AIDE² record retains, the scope of its evidence, and the reasons the editors pair it with other work. Set `language` to `"zh"` to read the corresponding annotations in Chinese.

```python
import json
from pathlib import Path

catalog = json.loads(Path("data/catalog.json").read_text(encoding="utf-8"))
studies = {study["id"]: study for study in catalog["studies"]}
focus = "aide-squared"
language = "en"

study = studies[focus]
print(study["title"], study["url"], sep="\n")
print(study["retained"][language])
print(study["evidence"][language])

for comparison in catalog["comparisons"]:
    endpoints = (comparison["source"], comparison["target"])
    if focus in endpoints:
        other = next(study_id for study_id in endpoints if study_id != focus)
        print(studies[other]["name"], comparison["reason"][language], sep=" — ")
```

The catalog records the status of the cited work in this edition. If a publication revises a result, keep the original study ID, attach the correction and explain which inference changes. [Contribution guide](../CONTRIBUTING.md)
