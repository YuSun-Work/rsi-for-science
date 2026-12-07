# Contributing to the survey companion

A contribution helps a reader verify a claim about a scientific result or the researcher that produced it. You can suggest a study, correct an interpretation, or explain why two studies deserve to be compared. [Open an issue](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) or propose an edit in a pull request.

## Suggest or correct a study

1. **Identify the record.** Give the title, year, primary field and DOI, publisher URL or versioned preprint. Check the [catalog](resources/atlas-index.md) for another version of the same work.
2. **Name the observation.** Identify the result and the figure, table, page or section that supports it. For a correction, preserve the original source and link the correcting publication.
3. **Follow the method.** Describe what a subsequent investigation could inherit, who used it, where it was tested, and the conditions under which the comparison holds.
4. **Explain the comparison.** If proposing a new pair, name the two studies and the scientific question that connects them. A measured result, a traced decision, and a proposed experiment have different evidential status. [Claim definitions and examples](docs/evidence-map.md)

For example, a battery campaign can show that early estimates influenced which protocol was tested next. Evidence for a better *selection rule* would also need a later campaign using the revised rule and a comparable starting point. State which experiment the authors report. [Example study record](resources/fields/energy.md#study-battery-optimization)

## Edit the catalog

[The JSON catalog](data/catalog.json) supplies the paper directory in both READMEs and the English and Chinese field guides. A study belongs to one primary field and one named subfield. Edit a study there and keep its ID stable. Include both language versions of the contribution, retained object and evidence boundary. A comparison references two study IDs and supplies a bilingual explanation. The [data guide](data/README.md) gives a query you can run locally.

Regenerate the pages with Python 3.9 or later, inspect the resulting Markdown diff, and run the same checks used on pull requests.

```sh
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
python3 scripts/check_links.py
```

The generator also updates the section between the study-directory markers in both READMEs. The surrounding narrative can be edited directly. The link checker checks repository paths and section anchors. Open any external publication or code links you change and confirm that they identify the cited version. A working URL alone cannot verify an interpretation.

## Keep editions traceable

The [manuscript](paper/survey.pdf), its [242-entry bibliography](paper/references.bib) and the page numbers in the [reading guide](docs/reading-guide.md) belong to one edition. When changing the manuscript, verify its section numbers and byline, and update the citation files if the publication record changes.

When adding an atlas edition, update its date and the [reading notes](docs/edition-notes.md), describe additions and corrections, and reconcile the counts in both repository overviews and their bilingual scope badges in `assets/navigation/`. Preserve the original evidence and the source of a subsequent reassessment. [A-Lab correction example](resources/evidence.md) · [Website repository](https://github.com/SciAporia/ai4science-atlas)
