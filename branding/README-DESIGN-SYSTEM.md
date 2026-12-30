# EloNext — README Design System

Documentation identity inspired by the clarity of mature open-source projects, including Supabase. It is not a copy of their interface, logo or text.

## Header

Use the project's real mark, existing title, a concise description and a row of links. Use local assets; do not invent screenshots or certifications. Show a real product image only if it exists in the repository. A project without a verified logo uses its name.

```html
<p align="center">
  <img src="path/to/your-logo.svg" alt="Project name" width="88">
</p>
```

```markdown
# Project name

[![Language](https://img.shields.io/github/languages/top/OWNER/REPO?style=for-the-badge&color=2563EB)](https://github.com/OWNER/REPO)
[![Last commit](https://img.shields.io/github/last-commit/OWNER/REPO/main?style=for-the-badge&color=EA580C)](https://github.com/OWNER/REPO/commits/main/)

[Documentation](docs/) · [Releases](https://github.com/OWNER/REPO/releases)
```

## Identity and verification

- Blue `#2563EB`, orange `#EA580C`, ink `#111827`; keep each project's existing logo colors.
- Preserve the entire original README, language variants, licensing and actual status. Add navigation only to verified sections and destinations.
- Use dynamic badges for public metadata. For private repositories use generic badges and authenticated native indicators, never third-party URLs that identify a private project.
- No fake screenshots, scores, certifications or claims. Application tests and device validation are independent of documentation changes.
- No remote JavaScript, dependent banner generators or unnecessary animation. Keep documentation assets separate from product assets.

See [governance](../docs/governance.md).
