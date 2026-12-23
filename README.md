# Maths visualizations

Interactive visualizations for teaching. Each one is a standalone page in its own folder and loads nothing from other websites.

| Subject | Visualization | Folder |
| --- | --- | --- |
| Analysis | Forms of continuity | [`analysis/continuity`](analysis/continuity) |
| Linear algebra | Change of basis diagrams | [`linear-algebra/change-of-basis`](linear-algebra/change-of-basis) |
| Linear algebra | Permutation cycles (English only) | [`linear-algebra/permutations`](linear-algebra/permutations) |
| Algebra | Group actions and the orbit-stabilizer theorem | [`algebra/group-actions`](algebra/group-actions) |
| Constraint satisfaction | Zhuk’s algorithm for finite-domain CSPs (English only) | [`csp/zhuk-algorithm`](csp/zhuk-algorithm) |
| Constraint satisfaction | Linear Datalog: the proof, for the paper of Bodirsky and Starke (English only) | [`csp/linear-datalog`](csp/linear-datalog) |
| Geometry | Einstein tile and other tilings | [`geometry/einstein-tile`](geometry/einstein-tile) |

## Put it online

In the repository, open **Settings → Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`. The pages then have these addresses:

- `https://<username>.github.io/<repository>/` (overview)
- `https://<username>.github.io/<repository>/analysis/continuity/`
- `https://<username>.github.io/<repository>/linear-algebra/change-of-basis/`
- `https://<username>.github.io/<repository>/linear-algebra/permutations/`
- `https://<username>.github.io/<repository>/algebra/group-actions/`
- `https://<username>.github.io/<repository>/csp/zhuk-algorithm/`
- `https://<username>.github.io/<repository>/csp/linear-datalog/`
- `https://<username>.github.io/<repository>/geometry/einstein-tile/`

The continuity page opens in a given language with `#en`, `#de`, `#es`, `#fr`, `#it`, `#tr`, `#uk` or `#zh` at the end of its address.
The change of basis page opens a given example with `#map`, `#change`, `#transition`, `#endo`, `#compose` or `#poly`, and in a given language with, for example, `#de-transition`.
The group actions page opens a given example with `#cyc`, `#sq`, `#diag`, `#col`, `#face`, `#edge`, `#corn`, `#conj`, `#cau`, `#wie`, `#cos`, `#syl` or `#cnt`, and in a given language with, for example, `#de-wie`.
The page on Zhuk’s algorithm opens a given example with `#horn`, `#twosat`, `#rps`, `#linear`, `#irreducible`, `#weaker`, `#absorb`, `#quotient`, `#lift`, `#nolift` or `#all`.
The linear Datalog page opens a statement with its LaTeX label, for example `#lem:root` or `#prop:transfer` (a hyphen instead of the colon also works), and a template of the induction with, for example, `#induction-G-A0`.
The tiling page opens a given tiling with, for example, `#hat`, `#spectre` or `#penrose`.

## Links from the linear Datalog paper

In the paper, `\webmark{lem:root}` puts a link to the page of that statement into the margin. After a change, run `python3 csp/linear-datalog/check.py paper.tex paper.aux`. It lists marks without a page and updates the statement numbers on the website. The statements themselves are copied from the paper, so they have to be updated on the website when their wording changes.

## Add a visualization

1. Create a folder such as `linear-algebra/projections/`. Use lowercase letters and hyphens.
2. Put the page in it as `index.html`, with a 16:9 screenshot named `preview.jpg`.
3. Add an entry to the `SUBJECTS` list in the top-level `index.html`, and a row to the table above.

Renaming or moving a folder changes its address and breaks existing links.

## Third-party material

- `geometry/einstein-tile/index.html` contains code adapted from hatviz by Craig S. Kaplan (BSD 3-Clause). The licence text is in the file and must stay there.
- `csp/linear-datalog/index.html` contains eight letters of the STIX Two Math font (SIL Open Font License 1.1).
- The Jost font in `geometry/einstein-tile/fonts` and the Figtree font in `linear-algebra/permutations/fonts` are under the SIL Open Font License, included in each folder as `LICENSE.txt`.
