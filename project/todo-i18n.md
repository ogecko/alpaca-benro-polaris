# TODO: Internationalisation (i18n) for v3.0 — Chinese + French

Source: GoldLoong's contribution in [issue #42](https://github.com/ogecko/alpaca-benro-polaris/issues/42#issuecomment-7704914919)
(2026-12-14), implemented in the fork <https://github.com/GoldLoong/alpaca-benro-polaris-zh> (branch `main`).
Fetched locally as git remote `goldloong`.

Note: the fork has **no shared git history** with this repo (files copied into a fresh repo from v2.2.0),
so it cannot be merged directly. Compare with `git diff v2.2.0 goldloong/main -- <paths>`.

## Size of the change

| Area | Change |
|---|---|
| Pilot UI (35 `.vue`/`.ts` files) | +1,064 / −768 lines, almost all mechanical `t('…')` wrapping (704 calls) |
| New i18n code | `pilot/src/i18n/index.ts` (74 lines), `pilot/src/boot/i18n.ts` (29 lines), `vue-i18n` dependency |
| Driver (Python) | ~30 lines: `/locales/{file}.json` route in `app_web.py` (`LocalePackResource`, path-traversal checked) |
| `driver/locales/zh-CN.json` | 838 strings (23 left identical to English) |
| `pilot/public/catalog_top25_lg_zh.json` | 8,327 lines: full translated copy of the catalog (Name + Notes) |

**Do not take:**
- `pilot/dist/` (~150 built files): we build ourselves.
- `driver/config.toml`: all comments translated to Chinese (contradicts their stated convention) and `language = 'zh-CN'` set as default.
- `pilot/quasar.config.ts` change `vueTsc: false` (turns off type-checking). Keep only the `'i18n'` boot entry.
- `README.md` additions.

Merge risk into v3.0 is low: `dev3_0` differs from v2.2.0 in only 3 of the 35 touched Pilot files (~10 lines).

## Assessment of the approach

Good:
- `vue-i18n` (Composition API) is the standard choice for Quasar; Quasar's built-in UI text switches with it.
- English text as key, falling back to English when a translation is missing. Readable for translators;
  placeholders use proper interpolation (`{n}`, `{cmd}`); no keys contain characters vue-i18n misreads.
- Packs served by the driver at runtime: add a language by dropping in a file, no rebuild.

Weaknesses to fix before merging:
1. **Not really "copy the file for French".** `normalizeLocale()` and the Quasar lang pack are hardcoded
   to `en` / `zh-CN`; any other language silently falls back to English.
2. **Language set in `config.toml`** (global per driver), no selector in Pilot. Should be a Pilot setting
   defaulting to `navigator.language`, with `config.toml` as an optional override.
3. **English-as-key maintenance cost.** Editing English wording (even typo fixes like "Lattitude")
   silently orphans that translation in every locale. Needs a key-check script.
4. **Full catalog copy per language doesn't scale** (8k lines each; catalog fixes needed N times).
   Use a per-language overlay keyed by `MainID` with just `{Name, Notes}`, merged at load time.
5. **Driver-side text not translated** (log lines, errors, status text from Python). Fine for v1 of i18n.

## Plan

- [ ] 1. Branch `feature/i18n` from `dev3_0`.
- [ ] 2. Copy across source only from `goldloong/main`: `pilot/src/**`, `pilot/package.json` + `package-lock.json`,
      the `'i18n'` boot entry in `quasar.config.ts` (not `vueTsc`), the `app_web.py` route, `driver/locales/zh-CN.json`.
      Credit GoldLoong with a `Co-authored-by` line.
- [ ] 3. Generalise language handling:
  - [ ] Discover available locales from `driver/locales/` (driver serves a list).
  - [ ] Map Quasar language packs via a lookup table, not if/else.
  - [ ] Language selector in Pilot settings, default `navigator.language`, `config.toml` optional override.
- [ ] 4. Convert the Chinese catalog into an overlay (`catalog_i18n/zh-CN.json`), generated from their file.
      Keep their search improvements (Chinese + English constellation names, name matches ranked first).
- [ ] 5. Key-check script: compare `t()` calls in source against each locale file (missing / orphaned keys);
      also generates a ready-to-translate skeleton for a new locale.
- [ ] 6. French (`fr-FR.json`):
  - [ ] Machine-translate a first draft; keep astronomy terms consistent (*monture*, *suivi*, *mise en station*).
  - [ ] Ask a French-speaking user to review before release.
  - [ ] Catalog overlay later (Messier/NGC names are largely universal).
- [ ] 7. Reply on issue #42: thank GoldLoong, explain the restructuring, invite them to review the generalised
      version or send future work as a PR against `dev3_0`.

Estimate: steps 2–5 about a day's work.
