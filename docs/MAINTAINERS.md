# Maintainer guide

Technical documentation for maintaining **RoboLacyTech/software-distribution**: repository layout, data formats, versioning, publishing releases, validation and adding products.

This repository contains **metadata only**: a central catalog (`catalog.json`) and one manifest per product. Downloadable files are published as **GitHub Release assets** and are never committed. No source code is published here.

The catalog is designed to be read by **RoboLacyTech Hub** and any other client: a new product or version becomes available by editing JSON files, without changing client code.

## Current products

| Product | Type | Manifest |
|---|---|---|
| ProtoCode | Application | [`applications/protocode`](../applications/protocode/manifest.json) |
| IndustryLab 3D | Application | [`applications/industrylab-3d`](../applications/industrylab-3d/manifest.json) |
| IndustryLab Fluid | Application | [`applications/industrylab-fluid`](../applications/industrylab-fluid/manifest.json) |
| IndustryLab Electric (in development) | Application | [`applications/industrylab-electric`](../applications/industrylab-electric/manifest.json) |
| IndustryLab Digital Twin (in development) | Application | [`applications/industrylab-digital-twin`](../applications/industrylab-digital-twin/manifest.json) |
| RoboLacyTech Hub (hidden) | Tool | [`tools/robolacytech-hub`](../tools/robolacytech-hub/manifest.json) |
| RoboLacyTech CLI | Tool | [`tools/robolacytech-cli`](../tools/robolacytech-cli/manifest.json) |
| RoboLacyTech Arduino Library | Library | [`tools/robolacytech-arduino`](../tools/robolacytech-arduino/manifest.json) |

## Repository structure

```
software-distribution/
├── catalog.json                  Central catalog: every product the clients can discover
├── applications/                 Manifests of end-user programs
│   └── <product-id>/manifest.json
├── tools/                        Manifests of tools and libraries
│   ├── robolacytech-cli/manifest.json
│   └── robolacytech-arduino/manifest.json
├── hub/hub.json                  Links, news and videos shown by RoboLacyTech Hub
├── schemas/                      JSON Schemas
│   ├── catalog.schema.json
│   ├── manifest.schema.json
│   └── hub.schema.json
├── scripts/validate.py           Consistency checks (run locally and in GitHub Actions)
├── .github/workflows/            Validation workflow
├── docs/MAINTAINERS.md           This guide
└── assets/                       README images (assets/software/) and catalog icons (assets/icons/)
```

Branch: a single `main` branch. Everything on `main` is considered published.

## How clients use it

1. Download `catalog.json`:
   `https://raw.githubusercontent.com/RoboLacyTech/software-distribution/main/catalog.json`
2. For each product with `status` other than `hidden`, download its manifest: the raw base URL followed by the `manifest` path, e.g.
   `https://raw.githubusercontent.com/RoboLacyTech/software-distribution/main/tools/robolacytech-cli/manifest.json`
3. Pick the release given by `latest` (or the newest `beta` release, if the user opted in) and the package that matches the user's `platform` and `architecture`, falling back to `any`.
4. Download the package from its `url`, verify its `size` and `sha256`, then install it according to its `packageType`.

A product with `"latest": null` and no releases is known but not yet downloadable. Clients must ignore properties they do not understand, so new optional fields can be added without breaking older clients. `schemaVersion` changes only for breaking changes.

## Data format

Both files are validated by the JSON Schemas in [`schemas/`](../schemas). Editors such as VS Code use the `$schema` property to validate and autocomplete them.

### `catalog.json`

```json
{
  "schemaVersion": 1,
  "publisher": "RoboLacyTech",
  "homepage": "https://robolacytech.com/",
  "products": [
    {
      "id": "robolacytech-cli",
      "name": "RoboLacyTech CLI",
      "type": "tool",
      "summary": "One-line description.",
      "manifest": "tools/robolacytech-cli/manifest.json",
      "icon": "https://raw.githubusercontent.com/RoboLacyTech/software-distribution/main/assets/icons/robolacytech.png",
      "homepage": "https://robolacytech.com/",
      "tags": ["cli", "automation"],
      "status": "active"
    }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `id` | Yes | Permanent identifier, lowercase kebab-case. Also the folder name and the release tag prefix. |
| `name` | Yes | Display name. |
| `type` | Yes | `application` (in `applications/`), `tool` or `library` (in `tools/`). |
| `summary` | Yes | One-line description. |
| `manifest` | Yes | Path of the manifest, relative to the repository root. |
| `icon`, `homepage`, `tags` | No | Presentation data for clients. |
| `status` | No | `active` (default), `hidden` or `deprecated`. |

### `manifest.json`

```json
{
  "schemaVersion": 1,
  "id": "robolacytech-cli",
  "name": "RoboLacyTech CLI",
  "type": "tool",
  "description": "Full description.",
  "publisher": "RoboLacyTech",
  "homepage": "https://robolacytech.com/",
  "documentation": "https://robolacytech.com/docs/protocode/guide/automation/",
  "latest": "1.0.0",
  "releases": [
    {
      "version": "1.0.0",
      "tag": "robolacytech-cli-v1.0.0",
      "date": "YYYY-MM-DD",
      "channel": "stable",
      "notes": "https://github.com/RoboLacyTech/software-distribution/releases/tag/robolacytech-cli-v1.0.0",
      "packages": [
        {
          "platform": "windows",
          "architecture": "x64",
          "packageType": "zip",
          "fileName": "robolacytech-cli-1.0.0-windows-x64.zip",
          "url": "https://github.com/RoboLacyTech/software-distribution/releases/download/robolacytech-cli-v1.0.0/robolacytech-cli-1.0.0-windows-x64.zip",
          "size": 0,
          "sha256": "<64 lowercase hex characters>"
        }
      ]
    }
  ]
}
```

> The release above only illustrates the format. The real manifests contain no releases until a file has actually been published.

**Product fields:** `id`, `name`, `type`, `description`, `publisher`, `latest` and `releases` are required; `homepage`, `documentation`, `icon`, `license` and `framework` (e.g. `arduino`) are optional.

**Optional product fields used by RoboLacyTech Hub**

| Field | Description |
|---|---|
| `localizedSummary`, `localizedDescription` | `{ "en": "...", "es": "..." }`. Shown instead of `summary` and `description`. See [languages](#languages). |
| `links` | `store` (e.g. itch.io, offered while there is no package for the user's system), `video`, `support`. |
| `detection` | How to recognize an installation: `windows.innoAppId`, `windows.executable`, `linux.debName`, `linux.executable`. **Required** to publish `exe`/`msi` (`innoAppId`) or `deb` (`debName`) packages: without it the Hub does not offer them. |
| `accent` | Accent color, `#RRGGBB`. |
| `banner` | URL of a wide image in `assets/software/`. |
| `screenshots` | URLs of 1600×900 images in `assets/screenshots/`. The Hub home page shows the first one large and the second one on the card. Use a new file name when an image changes. |
| `comingSoon` | `true` while the product is in development. Remove it with the first stable release. |

**Release fields**

| Field | Required | Description |
|---|---|---|
| `version` | Yes | Semantic version (`MAJOR.MINOR.PATCH`, optional `-beta.1` suffix). |
| `tag` | Yes | Git tag of the GitHub Release: `<id>-v<version>`. |
| `date` | Yes | Publication date, `YYYY-MM-DD`. |
| `channel` | Yes | `stable` or `beta`. |
| `notes` | No | URL of the release notes. |
| `minimumHubVersion` | No | Oldest Hub version able to install this release. |
| `highlights` | No | Main changes: `{ "en": ["..."], "es": ["..."] }`. |
| `packages` | Yes | One entry per downloadable file. |

**Package fields**

| Field | Required | Values |
|---|---|---|
| `platform` | Yes | `windows`, `linux`, `macos`, `any` |
| `architecture` | Yes | `x64`, `x86`, `arm64`, `any` |
| `packageType` | Yes | `exe` (Windows installer), `msi`, `deb` (Debian/Ubuntu), `zip`, `tar.gz` |
| `fileName` | Yes | Name of the release asset. |
| `url` | Yes | `https://github.com/RoboLacyTech/software-distribution/releases/download/<tag>/<fileName>` |
| `size` | Yes | Size in bytes. |
| `sha256` | Yes | Lowercase hexadecimal SHA-256 of the file. |
| `installArguments` | No | Arguments for `exe` / `msi` installers. The Hub only accepts `/SILENT /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- /CURRENTUSER /ALLUSERS` (`exe`) and `/qn /qb /quiet /passive /norestart` (`msi`); anything else is ignored. |

An Arduino library, for example, is published as a single `zip` package with `platform` and `architecture` set to `any`.

### `hub/hub.json`

Links (website, Patreon, coffee, YouTube...), news and videos shown by RoboLacyTech Hub. A `null` link is hidden.

**News.** Each news item has a permanent `id`, `date`, `kind` (`update`, `announcement`, `video`, `support`), localized `title` and `body`, and optionally `productId`, `image`, `link`, `linkLabel` and `expires` (last day shown).

**Videos.** Each video has the YouTube `id` (11 characters), `date`, `kind` (`tutorial`, `short`, `trailer`, `news`), localized `title` and optionally `products` (the sections where it appears; none means "Other videos"), `seconds` and `language` (spoken language).

### Languages

Localized texts accept `en`, `es`, `zh-CN`, `zh-TW`, `pt-BR`, `fr`, `de`, `it`, `nl`, `pl`, `tr`, `ru`, `ja`, `ko`, `vi` and `id`. Only `en` is required: it is shown when the user's language is missing.

## Versioning

- Every product is versioned independently with [Semantic Versioning](https://semver.org/): `MAJOR` for incompatible changes, `MINOR` for new features, `PATCH` for fixes.
- Each release is a Git tag and a GitHub Release named **`<product-id>-v<version>`**, created on `main`:

  | Product | Tag example |
  |---|---|
  | RoboLacyTech CLI | `robolacytech-cli-v1.0.0` |
  | RoboLacyTech Arduino Library | `robolacytech-arduino-v1.0.0` |
  | IndustryLab 3D (future) | `industrylab-3d-v1.0.0` |

- Release asset names follow `<product-id>-<version>-<platform>-<architecture>.<ext>`, e.g. `robolacytech-cli-1.0.0-windows-x64.zip`, `industrylab-3d-1.0.0-windows-x64.exe`, `industrylab-3d-1.0.0-linux-x64.deb`, `robolacytech-arduino-1.0.0.zip` (platform-independent files omit platform and architecture).
- Published tags and assets are never replaced. To fix a release, publish a new version.
- Pre-releases use a suffix (`1.1.0-beta.1`), `"channel": "beta"`, and are marked as *pre-release* on GitHub. `latest` always points to the newest **stable** version.

## Publishing a new version

1. **Build the files** in the product's private repository. Name them as described above.
2. **Compute size and SHA-256** of each file:

   ```powershell
   # Windows (PowerShell)
   Get-Item .\robolacytech-cli-1.0.0-windows-x64.zip | Select-Object Name, Length
   (Get-FileHash .\robolacytech-cli-1.0.0-windows-x64.zip -Algorithm SHA256).Hash.ToLower()
   ```

   ```bash
   # Linux
   stat -c '%n %s' industrylab-3d-1.0.0-linux-x64.deb
   sha256sum industrylab-3d-1.0.0-linux-x64.deb
   ```

3. **Create the GitHub Release** on `main` with the tag `<product-id>-v<version>`, write the release notes and upload the files as assets. With the GitHub CLI:

   ```bash
   gh release create robolacytech-cli-v1.0.0 robolacytech-cli-1.0.0-windows-x64.zip \
     --repo RoboLacyTech/software-distribution --target main \
     --title "RoboLacyTech CLI 1.0.0" --notes-file NOTES.md
   ```

4. **Update the manifest**: add the release at the top of `releases`, with the real `url`, `size` and `sha256` of every package, and set `latest` (stable releases only).
   The RoboLacyTech Hub repository includes a tool that does steps 2 and 4 on this local copy (it never uses git or the network):

   ```bash
   dotnet run --project tools/RltHub.Publisher -- add-release <path-to-software-distribution> protocode 1.0.0 \
     --notes-en notes.en.txt --notes-es notes.es.txt protocode-1.0.0-windows-x64.exe protocode-1.0.0-linux-x64.deb
   ```

5. **Check** that each `url` downloads and run the validation (see below).
6. **Commit to `main`**, e.g. `robolacytech-cli: release 1.0.0`. Clients see the new version as soon as the commit is pushed.

Order matters: publish the GitHub Release first and update the manifest last, so a manifest never points to a file that does not exist yet.

## Validation

Every push to `main` and every pull request that touches the catalog, manifests, schemas or icons runs the [Validate catalog](../.github/workflows/validate.yml) workflow. It checks that:

- `catalog.json` and every manifest are valid against their JSON Schemas;
- product ids are unique, and each catalog entry has an existing manifest in the right folder with the same `id` and `type`;
- no manifest exists without a catalog entry;
- each release tag is `<id>-v<version>`, each package `url` points to that tag, and `latest` is a stable release;
- package file names match their type, and installers have a `detection` rule;
- `hub/hub.json` is valid and its news and videos refer to existing products;
- referenced icons, banners, screenshots and images exist in `assets/`.

Run it locally before pushing (its only dependency is `jsonschema`):

```bash
pip install jsonschema
python scripts/validate.py
```

## Adding a new product

1. Choose a permanent `id` (e.g. `industrylab-3d`).
2. Create `applications/<id>/manifest.json` for a program, or `tools/<id>/manifest.json` for a tool or library, with `"latest": null` and `"releases": []`.
3. Optionally add a square 256×256 PNG icon to `assets/icons/`.
4. Add the product to the public [README](../README.md) (Applications or Tools & Libraries).
5. Add the product to `products` in `catalog.json`. Use `"status": "hidden"` to prepare it without showing it to users.
6. Publish its first version following the procedure above.
