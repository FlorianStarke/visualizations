# Maths visualizations

Interactive visualizations for teaching. Each one is a standalone page in its own folder and loads nothing from other websites.

| Subject | Visualization | Folder |
| --- | --- | --- |
| Analysis | Forms of continuity | [`analysis/continuity`](analysis/continuity) |
| Geometry | Einstein tile and other tilings | [`geometry/einstein-tile`](geometry/einstein-tile) |

## Put it online

In the repository, open **Settings → Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`. The pages then have these addresses:

- `https://<username>.github.io/<repository>/` (overview)
- `https://<username>.github.io/<repository>/analysis/continuity/`
- `https://<username>.github.io/<repository>/geometry/einstein-tile/`

The continuity page opens in a given language with `#en`, `#de`, `#es`, `#fr`, `#it`, `#tr`, `#uk` or `#zh` at the end of its address.
The tiling page opens a given tiling with, for example, `#hat`, `#spectre` or `#penrose`.

## Add a visualization

1. Create a folder such as `linear-algebra/eigenvectors/`. Use lowercase letters and hyphens.
2. Put the page in it as `index.html`, with a 16:9 screenshot named `preview.jpg`.
3. Add an entry to the `SUBJECTS` list in the top-level `index.html`, and a row to the table above.

Renaming or moving a folder changes its address and breaks existing links.

## Third-party material

- `geometry/einstein-tile/index.html` contains code adapted from hatviz by Craig S. Kaplan (BSD 3-Clause). The licence text is in the file and must stay there.
- The Jost font in `geometry/einstein-tile/fonts` is under the SIL Open Font License, included as `LICENSE.txt`.
