# GitHub Pages deployment

The dedicated repository is [BioEM-ir/biem-book](https://github.com/BioEM-ir/biem-book). It is a project site, so its public path is [https://bioem-ir.github.io/biem-book/](https://bioem-ir.github.io/biem-book/). The workflow uses that subpath and uploads `_build/academy`.

## Setup and retry

1. Confirm public Pages creation is allowed in the organization under **Settings → Member privileges → Pages creation**.
2. In [the repository’s Pages settings](https://github.com/BioEM-ir/biem-book/settings/pages), set **Source** to **GitHub Actions**.
3. Push to `main`, or select **Run workflow** in [Build and publish BioEM Academy](https://github.com/BioEM-ir/biem-book/actions/workflows/pages.yml).
4. Confirm the build and deploy jobs succeed. Open the public homepage, a deep lesson link and the unlisted development demo. Verify the URL retains `/biem-book/` and that fonts, search, math and widget scripts load.

The organization-level setting controls creation of public Pages sites. The repository setting selects the deployment workflow. [GitHub organization Pages policy](https://docs.github.com/en/organizations/managing-organization-settings/managing-the-publication-of-github-pages-sites-for-your-organization) · [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

A later BioEM.ir edit can use this link after the live site is verified.

```html
<a href="https://bioem-ir.github.io/biem-book/">BioEM Academy</a>
```
