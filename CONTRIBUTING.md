# Contributing to the survey companion

A useful contribution helps a reader verify a claim about scientific discovery or about the researcher that produced it. [Open an issue](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) to suggest a change, or edit the relevant Markdown file and open a pull request.

## Correct an entry

Identify the entry, manuscript section, or passage. Link the primary source and give the version, figure, table, or page that supports the correction. If a result changed after publication, distinguish the original finding, the later interpretation, and which conclusions depend on the change. Link the correction alongside the original.

## Suggest a study

1. Give the title, year, primary field, and a DOI, publisher URL, or versioned preprint.
2. Describe the scientific outcome or the decision that changed. For a claim of retained capability, name what persisted, who used it next, and on which fresh task it was tested.
3. Identify the comparison. For example, two systems might reach different terminal scores, or two update procedures might teach copies of the same starting researcher. State which comparison the authors actually ran and where to find it.
4. Suggest a place for the entry in the [selected readings](resources/README.md), with one sentence explaining what a reader can learn from the study. Check the [atlas index](resources/atlas-index.md) for an existing record or an earlier version.

## Keep editions traceable

The [paper PDF](paper/survey.pdf), its [reference library](paper/references.bib), and the printed page numbers in the [reading guide](docs/reading-guide.md) refer to the same manuscript. When updating the manuscript, check those three together and update the citation files if the byline or publication record changes. Papers added to the reading list after an edition can carry their own source and date.

The nine-branch index records a dated ARBOR snapshot. When importing a new edition, record the snapshot date and scope, keep one row per study, and update the counts and dates in both repository overviews. For an interactive atlas change, use the [website repository](https://github.com/SciAporia/ai4science-atlas).

Preview the changed Markdown on GitHub and open the primary links you edited. Run the same internal navigation check as the pull-request workflow from the repository root using Python 3.9 or later.

```sh
python3 scripts/check_links.py
```
