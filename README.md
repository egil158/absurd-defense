# Absurd Defenses

A collection of short dialogues about how statistics defends itself beyond right and wrong.

## Preview and rebuild

Open the included `index.html` directly in your browser. To regenerate it after editing a CSV or `page.tmpl`, run this command in the project folder.

```sh
python3 build.py
```

Then open or reload `index.html`. No local web server or third-party packages are required.

## Edit the cases

Edit `defenses.csv` in UTF-8. Each row has four columns.

| Column | Contents |
| --- | --- |
| `id` | Unique, lowercase permalink ID such as `lebron`. Keep existing IDs to preserve links. |
| `category` | The defense tactic shown in the category menu. |
| `defense` | First sentence. What someone says to defend the result. |
| `response` | Second sentence. Your question or comeback. |

The first 10 rows appear in **Top 10**, in CSV order. All other views group cases by category and shared response. An existing category label adds the case to that category. A new label creates a new category button.

## Write a category note

Open `categories.csv` and write in the `commentary` cell next to the category. The `category` value matches the label in `defenses.csv`. For a new category, add one row using that same label.

A note appears under **My Take** above the cases in that category. Empty notes stay hidden. For a multi-paragraph note, put the whole text in one CSV cell with a blank line between paragraphs.

## Publish on GitHub Pages

Run `python3 build.py` and commit the regenerated `index.html` to the repository root on `main` along with your source changes. Under **Settings → Pages**, select **Deploy from a branch** and choose `main` with `/(root)`.

[GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
