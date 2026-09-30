# Sports Tracker Skills

Marketplace distribution package. GitHub publication does not confirm workspace import or installed-client loading. Verify those separately.

## Structure

- Marketplace: **Sports Tracker**, catalog at `.agents/plugins/marketplace.json`.
- Plugin: **Sports Tracker Skills**, version `0.1.0`, under `plugins/sports-tracker-skills`.
- Five skills: product discovery, competitive analysis, product requirements, risk review and growth validation.
- Repository: `ESGEE-0562/tracker-skills`, supplied by Sarah. Repository visibility was public at preparation. Include reusable methods only; keep project briefs and research outside this repository.

## Source ownership

Reusable masters are sibling skill folders in Sarah's designated `CHATGPT/SKILLS` library. The existing competitive-analysis master is preserved. The first four were extracted from the project's role instructions. Generated plugin files are distribution snapshots, not independently editable sources. `docs/source-provenance.json` records source hashes. The project INSTRUCTIONS files own the current brief and role-specific application; they point to the reusable method rather than duplicating it.

Project research, current audiences, device selections, watch models, sport rules and results stay in the Tracker Pocket project. This package does not include the competitor report, account credentials or other business records. Read the active project's instructions when using these skills.

## Build and check

```sh
python3 scripts/build.py --library ..
python3 scripts/validate.py
```

Build only from the maintained skill masters. For a release, update the plugin version, rebuild and validate, then commit and push the approved package. Track GitHub publication, marketplace sync and installed-client readback separately.

## Workspace import

After the approved package has been pushed:

- Source: `https://github.com/ESGEE-0562/tracker-skills`
- Path: empty
- Branch: `main`
- Workspace settings > Plugins > Add > Import marketplace

Review import results and choose the plugin's installation policy explicitly. Do not change existing Eltee marketplace settings. Import enables ongoing sync according to workspace settings; repository contents must be reviewed before future publication.

Official guidance: https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github
