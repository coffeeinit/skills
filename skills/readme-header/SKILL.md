---
name: readme-header
description: Add a shieldcn banner and a centered badge row to the top of a GitHub README. Use this whenever the user asks to write, rewrite or polish a README, or mentions a README banner, header, hero or badges, even if they don't name shieldcn.
---

# README header

Every README opens with a banner, then a centered badge row, both adapting to GitHub light and dark themes.

## Inputs

| Input | Source | Default |
|---|---|---|
| `owner` | git remote | `coffeeinit` |
| `repo` | git remote or folder name | none |
| `title` | project name | `repo` |
| `subtitle` | one line from the README or repo description, about 60 characters at most | write one from the code |

Use only facts found in the repository. URL-encode `title` and `subtitle` (space as `+`, `,` as `%2C`, `&` as `%26`).

## Banner

URL: `https://shieldcn.dev/header/{preset}.svg?title={title}&subtitle={subtitle}&align=center`

Presets: `grid` (default, for tools and daemons), `graph`, `dots`, `surface`, `gradient`, `glow`, `transparent`. Add `logo={simple-icons slug}` when the language or platform has one (`erlang`, `rust`, `go`, `vuedotjs`).

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{banner}&mode=dark">
    <img alt="{title}: {subtitle, unencoded}" src="{banner}&mode=light" width="100%">
  </picture>
</p>
```

The banner carries the project name, so don't add an `# H1` that repeats it.

## Badges

Order: CI status, latest release, license, stars, last commit.

URL: `https://shieldcn.dev/github/{kind}/{owner}/{repo}.svg?variant=secondary&size=sm`, where `{kind}` is `ci`, `release`, `license`, `stars` or `last-commit`.

Put all five inside one `<p align="center">`, each like this:

```html
<a href="{link}">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{badge}&mode=dark">
    <img alt="{label}" src="{badge}&mode=light">
  </picture>
</a>
```

| Kind | Link (under `https://github.com/{owner}/{repo}`) |
|---|---|
| `ci` | `/actions/workflows/{file}` |
| `release` | `/releases/latest` |
| `license` | `/blob/HEAD/LICENSE` |
| `stars` | `/stargazers` |
| `last-commit` | `/commits` |

Leave out a badge that has nothing behind it: no workflow, no release or no license file.

## Check before finishing

1. Open each image URL, or run `curl -I`, when network access allows. Otherwise say the URLs are untested.
2. Confirm that no `{placeholder}` is left.
3. Confirm that the workflow file named in the CI link exists.
