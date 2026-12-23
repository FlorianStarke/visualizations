# Maths visualizations

Interactive visualizations for teaching. Each one is a standalone page in its own folder and loads nothing from other websites.

| Subject | Visualization | Folder |
| --- | --- | --- |
| Analysis | Forms of continuity | [`analysis/continuity`](analysis/continuity) |
| Linear algebra | Change of basis diagrams | [`linear-algebra/change-of-basis`](linear-algebra/change-of-basis) |
| Linear algebra | Permutation cycles (English only) | [`linear-algebra/permutations`](linear-algebra/permutations) |
| Algebra | Group actions and the orbit-stabilizer theorem | [`algebra/group-actions`](algebra/group-actions) |
| Constraint satisfaction | Zhuk’s algorithm for finite-domain CSPs (English only) | [`csp/zhuk-algorithm`](csp/zhuk-algorithm) |
| Geometry | Einstein tile and other tilings | [`geometry/einstein-tile`](geometry/einstein-tile) |

## Put it online

In the repository, open **Settings → Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`. The pages then have these addresses:

- `https://<username>.github.io/<repository>/` (overview)
- `https://<username>.github.io/<repository>/analysis/continuity/`
- `https://<username>.github.io/<repository>/linear-algebra/change-of-basis/`
- `https://<username>.github.io/<repository>/linear-algebra/permutations/`
- `https://<username>.github.io/<repository>/algebra/group-actions/`
- `https://<username>.github.io/<repository>/csp/zhuk-algorithm/`
- `https://<username>.github.io/<repository>/geometry/einstein-tile/`

The continuity page opens in a given language with `#en`, `#de`, `#es`, `#fr`, `#it`, `#tr`, `#uk` or `#zh` at the end of its address.
The change of basis page opens a given example with `#map`, `#change`, `#transition`, `#endo`, `#compose` or `#poly`, and in a given language with, for example, `#de-transition`.
The group actions page opens a given example with `#cyc`, `#sq`, `#diag`, `#col`, `#face`, `#edge`, `#corn`, `#conj`, `#cau`, `#wie`, `#cos`, `#syl` or `#cnt`, and in a given language with, for example, `#de-wie`.
The page on Zhuk’s algorithm opens a given example with `#horn`, `#twosat`, `#rps`, `#linear`, `#irreducible`, `#weaker`, `#absorb`, `#quotient`, `#lift`, `#nolift` or `#all`.
The tiling page opens a given tiling with, for example, `#hat`, `#spectre` or `#penrose`.

## Add a visualization

1. Create a folder such as `linear-algebra/projections/`. Use lowercase letters and hyphens.
2. Put the page in it as `index.html`, with a 16:9 screenshot named `preview.jpg`.
3. Add an entry to the `SUBJECTS` list in the top-level `index.html`, and a row to the table above.

Renaming or moving a folder changes its address and breaks existing links.

## Third-party material

- `geometry/einstein-tile/index.html` contains code adapted from hatviz by Craig S. Kaplan (BSD 3-Clause). The licence text is in the file and must stay there.
- The Jost font in `geometry/einstein-tile/fonts` and the Figtree font in `linear-algebra/permutations/fonts` are under the SIL Open Font License, included in each folder as `LICENSE.txt`.
