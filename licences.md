# Third-party licences

The Multicloud Placement Advisor is licensed under the Apache License 2.0 ([LICENSE](./LICENSE)). This file lists every
open-source component the product depends on and its licence. It has two parts:

- **[Part A, shipped](#part-a-shipped-with-the-product)**: what a deployment contains and runs. These are the
  Python packages in the Lambda package, the native libraries bundled inside those packages, the native libraries
  and fonts in the PDF renderer's Lambda layer, and the npm packages bundled into the web app.
- **[Part B, build, test and development only](#part-b-build-test-and-development-only)**: tools and packages used
  to build, test or develop the product. None of these is deployed.

The facts come from the components themselves:

- **Python packages:** each package's own metadata (`License-Expression`, `License`, licence classifiers) and its
  licence files. The runtime set is exactly what `scripts/deploy.py` packages: `requirements.txt` resolved for the Lambda
  (`manylinux2014_x86_64` wheels, or `manylinux_2_28_x86_64` for a package that publishes no `manylinux2014` wheel;
  Python 3.13).
- **Native libraries inside Python wheels:** the licence files the wheels ship (`numpy` `LICENSE.txt`, `pillow`
  `LICENSE`).
- **Layer:** the RPM database of the Amazon Linux 2023 build image. The layer build records each file's package,
  version and licence in `LICENSES.txt`, and copies each package's licence files into `licenses/`. Both are inside
  the layer.
- **npm packages:** the `license` field of each installed package in `app/frontend/node_modules`, with
  `package-lock.json` saying which are production and which are development dependencies.

---

## Licensing position

All components are open source. All but the items below are under permissive licences (MIT, BSD, Apache-2.0, ISC,
Zlib, PSF-2.0, 0BSD, MIT-CMU, CC0-1.0, public domain). The items below carry conditions to note.

### Weak copyleft, shipped

| Component | Where | Licence | Position |
|---|---|---|---|
| Pango, GLib (GObject, GIO, GModule), FriBidi, libthai, libdatrie, libblkid, libmount | Lambda layer (`/opt/lib`) | LGPL-2.0-or-later / LGPL-2.1-or-later | Used unmodified, as separate shared libraries that WeasyPrint opens at run time. The licence texts ship in the layer's `licenses/` folder. The corresponding source is the Amazon Linux 2023 source RPM of each version listed in [A3](#a3-pdf-renderer-layer-native-libraries-and-fonts). If the product is given to others, give them the licence texts (already in the layer) and say where the source is. |
| graphite2 | Lambda layer | (LGPL-2.0+ or GPL-2.0+ or MPL-1.1) and (Netscape or GPL-2.0+ or LGPL-2.0+) | As the LGPL libraries, under the LGPL option. |
| Pyphen | Python package (a WeasyPrint dependency) | GPL-2.0+, LGPL-2.1+ or MPL-1.1, your choice | Taken under LGPL-2.1+ or MPL-1.1. **Open item:** Pyphen also ships 84 hyphenation dictionaries, from LibreOffice, under GPL, LGPL and/or MPL. The headers of two (`hyph_ca.dic`, `hyph_ro_RO.dic`) name only the GPL, and 35 have no licence header. The product never uses them: the audit PDF's stylesheet does not turn hyphenation on (`hyphens` is not set), so WeasyPrint never loads a dictionary. They are still in the Lambda package. Leaving them out of the package (for example, `deploy.py` deleting `pyphen/dictionaries/` after `pip install`) would remove the question. That needs a decision and is not done. |

### Copyleft with an exception, shipped

| Component | Where | Licence | Position |
|---|---|---|---|
| GCC runtime (`libgfortran`) | Statically linked into OpenBLAS, inside the `numpy` wheel (`numpy.libs`) | GPL-3.0 with the GCC Runtime Library Exception | The exception allows distribution with programs under any licence. |

### Dual-licensed, shipped (the permissive option is taken)

| Component | Where | Licence | Position |
|---|---|---|---|
| FreeType | Lambda layer; inside the `pillow` wheel | FTL or GPL-2.0-or-later (with BSD-3-Clause, MIT and Zlib parts) | Taken under the FreeType License (FTL). FTL asks for a credit in the documentation: "Portions of this software are copyright © The FreeType Project (www.freetype.org). All rights reserved." |
| Zstandard | Inside the `pillow` wheel | BSD-3-Clause or GPL-2.0 | Taken under BSD-3-Clause. |
| python-dateutil | Python package | Apache-2.0 and BSD-3-Clause (dual) | Either. |

### Fonts, shipped

| Component | Where | Licence | Position |
|---|---|---|---|
| Liberation Sans and Liberation Mono 2.1.5 | Lambda layer (`/opt/fonts`); subsets are embedded in every audit PDF | SIL Open Font License 1.1 | OFL allows bundling and embedding. The licence text is in the layer (`licenses/liberation-sans-fonts/`, `licenses/liberation-mono-fonts/`). |

### Notice files (Apache-2.0)

Apache-2.0 components that ship a `NOTICE` file, for example the Cloudscape packages (`@cloudscape-design/*`), ask
that the notice be kept when the component is redistributed. The web app bundle is built from them. If the built app
is given to others, include their `NOTICE` and `THIRD-PARTY-LICENSES.txt` files (in
`node_modules/@cloudscape-design/*/`).

### Build, test and development only (not shipped)

| Component | Licence | Note |
|---|---|---|
| hypothesis, certifi (Python, tests) | MPL-2.0 | File-level copyleft; used unmodified and not shipped. |
| caniuse-lite (npm, build) | CC-BY-4.0 | Browser-support data used by the build tooling; not in the bundle. |
| veraPDF, OpenJDK (optional, to check a PDF is PDF/A) | veraPDF: GPL-3.0+ or MPL-2.0; OpenJDK: GPL-2.0 with the Classpath Exception | Installed separately (Homebrew); not part of the repository or the product. |

---

## Part A: shipped with the product

### A1. Python packages in the Lambda package (37)

`app/backend/requirements.txt` and every package it pulls in, as packaged for the Lambda.

| Package | Version | Licence | Source |
|---|---|---|---|
| annotated-doc | 0.0.7 | MIT | https://github.com/fastapi/annotated-doc |
| annotated-types | 0.8.0 | MIT | https://github.com/annotated-types/annotated-types |
| anyio | 4.16.0 | MIT | https://github.com/agronholm/anyio |
| boto3 | 1.44.23 | Apache-2.0 | https://github.com/boto/boto3 |
| botocore | 1.44.23 | Apache-2.0 | https://github.com/boto/botocore |
| brotli | 1.2.1 | MIT | https://github.com/google/brotli |
| cffi | 2.1.1 | MIT-0 | https://github.com/python-cffi/cffi |
| cssselect2 | 0.10.1 | BSD License | https://doc.courtbouillon.org/cssselect2/ |
| fastapi | 0.167.0 | MIT | https://github.com/fastapi/fastapi |
| fonttools | 4.69.1 | MIT | http://github.com/fonttools/fonttools |
| idna | 3.20 | BSD-3-Clause | https://github.com/kjd/idna |
| Jinja2 | 3.1.6 | BSD License | https://github.com/pallets/jinja/ |
| jmespath | 1.1.0 | MIT | https://github.com/jmespath/jmespath.py |
| mangum | 0.22.0 | MIT License | https://github.com/Kludex/mangum |
| MarkupSafe | 3.0.4 | BSD-3-Clause | https://github.com/pallets/markupsafe/ |
| numpy | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | https://numpy.org |
| opentelemetry-api | 1.46.1 | Apache-2.0 | https://github.com/open-telemetry/opentelemetry-python |
| pillow | 13.0.0 | MIT-CMU | https://python-pillow.github.io |
| pycparser | 3.12 | BSD-3-Clause | https://github.com/eliben/pycparser |
| pydantic | 2.14.4 | MIT | https://github.com/pydantic/pydantic |
| pydantic-settings | 2.16.4 | MIT | https://github.com/pydantic/pydantic-settings |
| pydantic_core | 2.50.5 | MIT | https://github.com/pydantic |
| pydyf | 0.13.0 | BSD License | https://www.courtbouillon.org/pydyf |
| pyphen | 0.19.0 | GPL-2.0-or-later OR LGPL-2.1-or-later OR MPL-1.1 | https://www.courtbouillon.org/pyphen |
| python-dateutil | 2.9.0.post0 | Dual License | https://github.com/dateutil/dateutil |
| python-dotenv | 1.2.4 | BSD-3-Clause | https://github.com/theskumar/python-dotenv |
| s3transfer | 0.19.3 | Apache License 2.0 | https://github.com/boto/s3transfer |
| six | 1.17.0 | MIT | https://github.com/benjaminp/six |
| starlette | 1.10.0 | BSD-3-Clause | https://github.com/Kludex/starlette |
| tinycss2 | 1.5.1 | BSD License | https://www.courtbouillon.org/tinycss2 |
| tinyhtml5 | 2.1.0 | MIT License | https://github.com/CourtBouillon/tinyhtml5 |
| typing-inspection | 0.4.5 | MIT | https://github.com/pydantic/typing-inspection |
| typing_extensions | 4.16.0 | PSF-2.0 | https://github.com/python/typing_extensions |
| urllib3 | 2.8.0 | MIT |  |
| weasyprint | 70.0 | BSD License | https://weasyprint.org/ |
| webencodings | 0.6.1 | BSD License | https://github.com/CourtBouillon/webencodings |
| zopfli | 0.4.3 | Apache-2.0 | https://github.com/fonttools/py-zopfli |

### A2. Native libraries bundled inside Python wheels

These ship inside the wheels in A1, as their own shared libraries.

| Library | Inside | Licence (from the wheel's licence file) |
|---|---|---|
| OpenBLAS, with LAPACK (`libscipy_openblas64_`) | numpy | BSD-3-Clause (LAPACK: BSD-3-Clause-Open-MPI) |
| GCC runtime (`libgfortran`, statically linked into OpenBLAS) | numpy | GPL-3.0-or-later WITH GCC-exception-3.1 |
| lapack-lite, dragon4, libdivide (compiled in) | numpy | BSD-3-Clause, MIT, Zlib |
| AOM, libavif, dav1d (AVIF images) | pillow | BSD-2-Clause |
| Brotli | pillow | MIT |
| bzip2 | pillow | bzip2 licence (BSD-style) |
| FreeType | pillow | FTL (or GPL-2.0-or-later) |
| HarfBuzz, raqm | pillow | Old MIT, MIT |
| Little CMS (lcms2) | pillow | MIT |
| libjpeg-turbo | pillow | IJG, BSD-3-Clause, Zlib |
| liblzma (XZ Utils) | pillow | 0BSD / public domain |
| libpng | pillow | PNG Reference Library License v2 |
| libtiff | pillow | libtiff licence (BSD-style) |
| libwebp, libsharpyuv, libyuv | pillow | BSD-3-Clause |
| OpenJPEG | pillow | BSD-2-Clause |
| libXau, libxcb, libXdmcp | pillow | MIT / X11 |
| zlib | pillow | Zlib |
| Zstandard | pillow | BSD-3-Clause (or GPL-2.0) |

### A3. PDF renderer layer: native libraries and fonts

Every library and font in `layers/weasyprint-<hash>.zip`, from `LICENSES.txt` inside the layer. The versions are
those of the current build. A rebuild (`scripts/build_layer.py --force`) takes the current Amazon Linux 2023 packages and
rewrites `LICENSES.txt`.

| File | Package (Amazon Linux 2023) | Version | Licence (rpm) |
|---|---|---|---|
| libblkid.so.1 | libblkid | 2.37.4-1.amzn2023.0.7 | LGPLv2+ |
| libbrotlicommon.so.1 | libbrotli | 1.1.0-1.amzn2023.0.2 | MIT |
| libbrotlidec.so.1 | libbrotli | 1.1.0-1.amzn2023.0.2 | MIT |
| libbz2.so.1 | bzip2-libs | 1.0.8-6.amzn2023.0.2 | BSD |
| libdatrie.so.1 | libdatrie | 0.2.13-1.amzn2023.0.2 | LGPLv2+ |
| LiberationMono-BoldItalic.ttf | liberation-mono-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationMono-Bold.ttf | liberation-mono-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationMono-Italic.ttf | liberation-mono-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationMono-Regular.ttf | liberation-mono-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationSans-BoldItalic.ttf | liberation-sans-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationSans-Bold.ttf | liberation-sans-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationSans-Italic.ttf | liberation-sans-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| LiberationSans-Regular.ttf | liberation-sans-fonts | 2.1.5-1.amzn2023.0.2 | OFL |
| libffi.so.8 | libffi | 3.4.4-1.amzn2023.0.1 | MIT |
| libfontconfig.so.1 | fontconfig | 2.13.94-2.amzn2023.0.2 | MIT and Public Domain and UCD |
| libfreetype.so.6 | freetype | 2.13.2-5.amzn2023.0.2 | (FTL OR GPL-2.0-or-later) AND BSD-3-Clause AND MIT AND MIT-Modern-Variant AND LicenseRef-Fedora-Public-Domain AND Zlib |
| libfribidi.so.0 | fribidi | 1.0.11-3.amzn2023.0.2 | LGPLv2+ and UCD |
| libgio-2.0.so.0 | glib2 | 2.82.2-771.amzn2023 | LGPL-2.1-or-later |
| libglib-2.0.so.0 | glib2 | 2.82.2-771.amzn2023 | LGPL-2.1-or-later |
| libgmodule-2.0.so.0 | glib2 | 2.82.2-771.amzn2023 | LGPL-2.1-or-later |
| libgobject-2.0.so.0 | glib2 | 2.82.2-771.amzn2023 | LGPL-2.1-or-later |
| libgraphite2.so.3 | graphite2 | 1.3.14-7.amzn2023.0.3 | (LGPLv2+ or GPLv2+ or MPLv1.1) and (Netscape or GPLv2+ or LGPLv2+) |
| libharfbuzz.so.0 | harfbuzz | 7.0.0-2.amzn2023.0.2 | MIT |
| libharfbuzz-subset.so.0 | harfbuzz | 7.0.0-2.amzn2023.0.2 | MIT |
| liblzma.so.5 | xz-libs | 5.2.5-9.amzn2023.0.2 | Public Domain |
| libmount.so.1 | libmount | 2.37.4-1.amzn2023.0.7 | LGPLv2+ |
| libpango-1.0.so.0 | pango | 1.54.0-2.amzn2023.0.4 | LGPL-2.0-or-later |
| libpangoft2-1.0.so.0 | pango | 1.54.0-2.amzn2023.0.4 | LGPL-2.0-or-later |
| libpcre2-8.so.0 | pcre2 | 10.40-1.amzn2023.0.5 | BSD |
| libpng16.so.16 | libpng | 1.6.37-10.amzn2023.0.13 | zlib |
| libselinux.so.1 | libselinux | 3.4-5.amzn2023.0.2 | Public Domain |
| libthai.so.0 | libthai | 0.1.28-6.amzn2023.0.2 | LGPLv2+ |
| libxml2.so.2 | libxml2 | 2.10.4-1.amzn2023.0.22 | MIT |
| libz.so.1 | zlib | 1.2.11-33.amzn2023.0.6 | zlib and Boost |

### A4. npm packages bundled into the web app (160)

The production dependency tree of `app/frontend/package.json` (`dependencies` and everything they pull in). Vite
bundles these into the built JavaScript and CSS.

| Package | Version | Licence |
|---|---|---|
| @babel/runtime | 7.29.7 | MIT |
| @cloudscape-design/collection-hooks | 1.0.100 | Apache-2.0 |
| @cloudscape-design/component-toolkit | 1.0.0-beta.169 | Apache-2.0 |
| @cloudscape-design/components | 3.0.1435 | Apache-2.0 |
| @cloudscape-design/design-tokens | 3.0.120 | Apache-2.0 |
| @cloudscape-design/global-styles | 1.0.73 | Apache-2.0 |
| @cloudscape-design/test-utils-core | 1.0.84 | Apache-2.0 |
| @cloudscape-design/theming-runtime | 1.0.118 | Apache-2.0 |
| @dnd-kit/accessibility | 3.1.1 | MIT |
| @dnd-kit/core | 6.3.1 | MIT |
| @dnd-kit/sortable | 7.0.2 | MIT |
| @dnd-kit/utilities | 3.2.2 | MIT |
| @formatjs/ecma402-abstract | 2.3.6 | MIT |
| @formatjs/fast-memoize | 2.2.7 | MIT |
| @formatjs/icu-messageformat-parser | 2.11.4 | MIT |
| @formatjs/icu-skeleton-parser | 1.8.16 | MIT |
| @formatjs/intl-localematcher | 0.6.2 | MIT |
| @material/material-color-utilities | 0.3.0 | Apache-2.0 |
| @types/debug | 4.1.13 | MIT |
| @types/estree | 1.0.9 | MIT |
| @types/estree-jsx | 1.0.5 | MIT |
| @types/hast | 3.0.5 | MIT |
| @types/mdast | 4.0.4 | MIT |
| @types/ms | 2.1.0 | MIT |
| @types/prop-types | 15.7.15 | MIT |
| @types/react | 18.3.31 | MIT |
| @types/unist | 3.0.3 | MIT |
| @types/unist | 2.0.11 | MIT |
| @ungap/structured-clone | 1.3.3 | ISC |
| ace-builds | 1.44.0 | BSD-3-Clause |
| agent-base | 6.0.2 | MIT |
| asynckit | 0.4.0 | MIT |
| axios | 1.22.0 | MIT |
| bail | 2.0.2 | MIT |
| call-bind-apply-helpers | 1.0.2 | MIT |
| ccount | 2.0.1 | MIT |
| character-entities | 2.0.2 | MIT |
| character-entities-html4 | 2.1.0 | MIT |
| character-entities-legacy | 3.0.0 | MIT |
| character-reference-invalid | 2.0.1 | MIT |
| clsx | 1.2.1 | MIT |
| combined-stream | 1.0.8 | MIT |
| comma-separated-tokens | 2.0.3 | MIT |
| cookie | 1.1.1 | MIT |
| css-selector-tokenizer | 0.8.0 | MIT |
| css.escape | 1.5.1 | MIT |
| cssesc | 3.0.0 | MIT |
| csstype | 3.2.3 | MIT |
| d3-path | 1.0.9 | BSD-3-Clause |
| d3-shape | 1.3.7 | BSD-3-Clause |
| date-fns | 2.30.0 | MIT |
| debug | 4.4.3 | MIT |
| decimal.js | 10.6.0 | MIT |
| decode-named-character-reference | 1.3.0 | MIT |
| delayed-stream | 1.0.0 | MIT |
| dequal | 2.0.3 | MIT |
| devlop | 1.1.0 | MIT |
| dom-helpers | 5.2.1 | MIT |
| dunder-proto | 1.0.1 | MIT |
| es-define-property | 1.0.1 | MIT |
| es-errors | 1.3.0 | MIT |
| es-object-atoms | 1.1.2 | MIT |
| es-set-tostringtag | 2.1.0 | MIT |
| estree-util-is-identifier-name | 3.0.0 | MIT |
| extend | 3.0.2 | MIT |
| fastparse | 1.1.2 | MIT |
| follow-redirects | 1.16.3 | MIT |
| form-data | 4.0.6 | MIT |
| function-bind | 1.1.2 | MIT |
| get-intrinsic | 1.3.0 | MIT |
| get-proto | 1.0.1 | MIT |
| gopd | 1.2.0 | MIT |
| has-symbols | 1.1.0 | MIT |
| has-tostringtag | 1.0.2 | MIT |
| hasown | 2.0.4 | MIT |
| hast-util-to-jsx-runtime | 2.3.6 | MIT |
| hast-util-whitespace | 3.0.0 | MIT |
| html-url-attributes | 3.0.1 | MIT |
| https-proxy-agent | 5.0.1 | MIT |
| inline-style-parser | 0.2.7 | MIT |
| intl-messageformat | 10.7.18 | BSD-3-Clause |
| is-alphabetical | 2.0.1 | MIT |
| is-alphanumerical | 2.0.1 | MIT |
| is-decimal | 2.0.1 | MIT |
| is-hexadecimal | 2.0.1 | MIT |
| is-plain-obj | 4.1.0 | MIT |
| js-tokens | 4.0.0 | MIT |
| jwt-decode | 4.0.0 | MIT |
| longest-streak | 3.1.0 | MIT |
| loose-envify | 1.4.0 | MIT |
| math-intrinsics | 1.1.0 | MIT |
| mdast-util-from-markdown | 2.0.3 | MIT |
| mdast-util-mdx-expression | 2.0.1 | MIT |
| mdast-util-mdx-jsx | 3.2.0 | MIT |
| mdast-util-mdxjs-esm | 2.0.1 | MIT |
| mdast-util-phrasing | 4.1.0 | MIT |
| mdast-util-to-hast | 13.2.1 | MIT |
| mdast-util-to-markdown | 2.1.2 | MIT |
| mdast-util-to-string | 4.0.0 | MIT |
| micromark | 4.0.2 | MIT |
| micromark-core-commonmark | 2.0.3 | MIT |
| micromark-factory-destination | 2.0.1 | MIT |
| micromark-factory-label | 2.0.1 | MIT |
| micromark-factory-space | 2.0.1 | MIT |
| micromark-factory-title | 2.0.1 | MIT |
| micromark-factory-whitespace | 2.0.1 | MIT |
| micromark-util-character | 2.1.1 | MIT |
| micromark-util-chunked | 2.0.1 | MIT |
| micromark-util-classify-character | 2.0.1 | MIT |
| micromark-util-combine-extensions | 2.0.1 | MIT |
| micromark-util-decode-numeric-character-reference | 2.0.2 | MIT |
| micromark-util-decode-string | 2.0.1 | MIT |
| micromark-util-encode | 2.0.1 | MIT |
| micromark-util-html-tag-name | 2.0.1 | MIT |
| micromark-util-normalize-identifier | 2.0.1 | MIT |
| micromark-util-resolve-all | 2.0.1 | MIT |
| micromark-util-sanitize-uri | 2.0.1 | MIT |
| micromark-util-subtokenize | 2.1.0 | MIT |
| micromark-util-symbol | 2.0.1 | MIT |
| micromark-util-types | 2.0.2 | MIT |
| mime-db | 1.52.0 | MIT |
| mime-types | 2.1.35 | MIT |
| mnth | 2.0.0 | MIT |
| ms | 2.1.3 | MIT |
| object-assign | 4.1.1 | MIT |
| oidc-client-ts | 3.5.0 | Apache-2.0 |
| parse-entities | 4.0.2 | MIT |
| prop-types | 15.8.1 | MIT |
| property-information | 7.2.0 | MIT |
| react | 18.3.1 | MIT |
| react-dom | 18.3.1 | MIT |
| react-is | 16.13.1 | MIT |
| react-is | 18.3.1 | MIT |
| react-markdown | 10.1.0 | MIT |
| react-oidc-context | 3.3.1 | MIT |
| react-router | 7.18.7 | MIT |
| react-router-dom | 7.18.7 | MIT |
| react-transition-group | 4.4.5 | BSD-3-Clause |
| remark-parse | 11.0.0 | MIT |
| remark-rehype | 11.1.2 | MIT |
| scheduler | 0.23.2 | MIT |
| set-cookie-parser | 2.7.3 | MIT |
| space-separated-tokens | 2.0.2 | MIT |
| stringify-entities | 4.0.4 | MIT |
| style-to-js | 1.1.21 | MIT |
| style-to-object | 1.0.14 | MIT |
| trim-lines | 3.0.1 | MIT |
| trough | 2.2.0 | MIT |
| tslib | 2.8.1 | 0BSD |
| unified | 11.0.5 | MIT |
| unist-util-is | 6.0.1 | MIT |
| unist-util-position | 5.0.0 | MIT |
| unist-util-stringify-position | 4.0.0 | MIT |
| unist-util-visit | 5.1.0 | MIT |
| unist-util-visit-parents | 6.0.2 | MIT |
| vfile | 6.0.3 | MIT |
| vfile-message | 4.0.3 | MIT |
| weekstart | 2.0.0 | MIT |
| weekstart | 1.1.0 | MIT |
| zwitch | 2.0.4 | MIT |

---

## Part B: build, test and development only

### B1. Python test and development packages (17)

`app/backend/requirements-dev.txt` on top of the runtime set, with the packages they pull in.

| Package | Version | Licence | Source |
|---|---|---|---|
| certifi | 2026.11.20 | MPL-2.0 | https://github.com/certifi/python-certifi |
| click | 8.5.1 | BSD-3-Clause | https://github.com/pallets/click/ |
| coverage | 7.18.0 | Apache-2.0 | https://github.com/coveragepy/coveragepy |
| h11 | 0.16.0 | MIT | https://github.com/python-hyper/h11 |
| httpcore | 1.0.9 | BSD-3-Clause | https://www.encode.io/httpcore/ |
| httpx | 0.29.0 | BSD-3-Clause | https://github.com/encode/httpx |
| hypothesis | 6.170.33 | MPL-2.0 | https://hypothesis.works |
| iniconfig | 2.3.1 | MIT | https://github.com/pytest-dev/iniconfig |
| packaging | 26.4 | Apache-2.0 OR BSD-2-Clause | https://github.com/pypa/packaging |
| pluggy | 1.7.0 | MIT | https://github.com/pytest-dev/pluggy |
| Pygments | 2.21.0 | BSD-2-Clause | https://pygments.org |
| pypdf | 7.3.1 | BSD-3-Clause | https://github.com/py-pdf/pypdf |
| pytest | 9.2.0 | MIT | https://docs.pytest.org/en/latest/ |
| pytest-cov | 7.1.0 | MIT | https://github.com/pytest-dev/pytest-cov |
| PyYAML | 6.0.4 | MIT | https://github.com/yaml/pyyaml |
| sortedcontainers | 2.4.0 | Apache 2.0 | http://www.grantjenks.com/docs/sortedcontainers/ |
| uvicorn | 0.56.0 | BSD-3-Clause | https://uvicorn.dev/ |

### B2. npm build and test packages (194)

The `devDependencies` of `app/frontend/package.json` and everything they pull in. This includes the
platform-specific binary packages of esbuild and Rollup, which install only on their own platform.

| Package | Version | Licence |
|---|---|---|
| @asamuzakjp/css-color | 3.2.0 | MIT |
| @babel/code-frame | 7.29.7 | MIT |
| @babel/compat-data | 7.29.7 | MIT |
| @babel/core | 7.29.7 | MIT |
| @babel/generator | 7.29.8 | MIT |
| @babel/helper-compilation-targets | 7.29.7 | MIT |
| @babel/helper-globals | 7.29.7 | MIT |
| @babel/helper-module-imports | 7.29.7 | MIT |
| @babel/helper-module-transforms | 7.29.7 | MIT |
| @babel/helper-plugin-utils | 7.29.7 | MIT |
| @babel/helper-string-parser | 7.29.7 | MIT |
| @babel/helper-validator-identifier | 7.29.7 | MIT |
| @babel/helper-validator-option | 7.29.7 | MIT |
| @babel/helpers | 7.29.7 | MIT |
| @babel/parser | 7.29.8 | MIT |
| @babel/plugin-transform-react-jsx-self | 7.29.7 | MIT |
| @babel/plugin-transform-react-jsx-source | 7.29.7 | MIT |
| @babel/template | 7.29.7 | MIT |
| @babel/traverse | 7.29.8 | MIT |
| @babel/types | 7.29.8 | MIT |
| @csstools/color-helpers | 5.1.0 | MIT-0 |
| @csstools/css-calc | 2.1.4 | MIT |
| @csstools/css-color-parser | 3.1.0 | MIT |
| @csstools/css-parser-algorithms | 3.0.5 | MIT |
| @csstools/css-tokenizer | 3.0.4 | MIT |
| @esbuild/aix-ppc64 | 0.25.12 | MIT |
| @esbuild/android-arm | 0.25.12 | MIT |
| @esbuild/android-arm64 | 0.25.12 | MIT |
| @esbuild/android-x64 | 0.25.12 | MIT |
| @esbuild/darwin-arm64 | 0.25.12 | MIT |
| @esbuild/darwin-x64 | 0.25.12 | MIT |
| @esbuild/freebsd-arm64 | 0.25.12 | MIT |
| @esbuild/freebsd-x64 | 0.25.12 | MIT |
| @esbuild/linux-arm | 0.25.12 | MIT |
| @esbuild/linux-arm64 | 0.25.12 | MIT |
| @esbuild/linux-ia32 | 0.25.12 | MIT |
| @esbuild/linux-loong64 | 0.25.12 | MIT |
| @esbuild/linux-mips64el | 0.25.12 | MIT |
| @esbuild/linux-ppc64 | 0.25.12 | MIT |
| @esbuild/linux-riscv64 | 0.25.12 | MIT |
| @esbuild/linux-s390x | 0.25.12 | MIT |
| @esbuild/linux-x64 | 0.25.12 | MIT |
| @esbuild/netbsd-arm64 | 0.25.12 | MIT |
| @esbuild/netbsd-x64 | 0.25.12 | MIT |
| @esbuild/openbsd-arm64 | 0.25.12 | MIT |
| @esbuild/openbsd-x64 | 0.25.12 | MIT |
| @esbuild/openharmony-arm64 | 0.25.12 | MIT |
| @esbuild/sunos-x64 | 0.25.12 | MIT |
| @esbuild/win32-arm64 | 0.25.12 | MIT |
| @esbuild/win32-ia32 | 0.25.12 | MIT |
| @esbuild/win32-x64 | 0.25.12 | MIT |
| @jridgewell/gen-mapping | 0.3.13 | MIT |
| @jridgewell/remapping | 2.3.5 | MIT |
| @jridgewell/resolve-uri | 3.1.2 | MIT |
| @jridgewell/sourcemap-codec | 1.5.5 | MIT |
| @jridgewell/trace-mapping | 0.3.31 | MIT |
| @napi-rs/lzma-linux-x64-gnu | 1.5.1 | MIT |
| @rolldown/pluginutils | 1.0.0-beta.27 | MIT |
| @rollup/rollup-android-arm-eabi | 4.62.5 | MIT |
| @rollup/rollup-android-arm64 | 4.62.5 | MIT |
| @rollup/rollup-darwin-arm64 | 4.62.5 | MIT |
| @rollup/rollup-darwin-x64 | 4.62.5 | MIT |
| @rollup/rollup-freebsd-arm64 | 4.62.5 | MIT |
| @rollup/rollup-freebsd-x64 | 4.62.5 | MIT |
| @rollup/rollup-linux-arm-gnueabihf | 4.62.5 | MIT |
| @rollup/rollup-linux-arm-musleabihf | 4.62.5 | MIT |
| @rollup/rollup-linux-arm64-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-arm64-musl | 4.62.5 | MIT |
| @rollup/rollup-linux-loong64-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-loong64-musl | 4.62.5 | MIT |
| @rollup/rollup-linux-ppc64-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-ppc64-musl | 4.62.5 | MIT |
| @rollup/rollup-linux-riscv64-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-riscv64-musl | 4.62.5 | MIT |
| @rollup/rollup-linux-s390x-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-x64-gnu | 4.62.5 | MIT |
| @rollup/rollup-linux-x64-musl | 4.62.5 | MIT |
| @rollup/rollup-openbsd-x64 | 4.62.5 | MIT |
| @rollup/rollup-openharmony-arm64 | 4.62.5 | MIT |
| @rollup/rollup-win32-arm64-msvc | 4.62.5 | MIT |
| @rollup/rollup-win32-ia32-msvc | 4.62.5 | MIT |
| @rollup/rollup-win32-x64-gnu | 4.62.5 | MIT |
| @rollup/rollup-win32-x64-msvc | 4.62.5 | MIT |
| @standard-schema/spec | 1.1.0 | MIT |
| @types/babel__core | 7.20.5 | MIT |
| @types/babel__generator | 7.27.0 | MIT |
| @types/babel__template | 7.4.4 | MIT |
| @types/babel__traverse | 7.28.0 | MIT |
| @types/chai | 5.2.3 | MIT |
| @types/deep-eql | 4.0.2 | MIT |
| @types/node | 26.6.11 | MIT |
| @types/react-dom | 18.3.7 | MIT |
| @typescript/typescript-aix-ppc64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-darwin-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-darwin-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-freebsd-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-freebsd-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-arm | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-loong64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-mips64el | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-ppc64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-riscv64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-s390x | 7.0.2 | Apache-2.0 |
| @typescript/typescript-linux-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-netbsd-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-netbsd-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-openbsd-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-openbsd-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-sunos-x64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-win32-arm64 | 7.0.2 | Apache-2.0 |
| @typescript/typescript-win32-x64 | 7.0.2 | Apache-2.0 |
| @vitejs/plugin-react | 4.7.0 | MIT |
| @vitest/expect | 4.1.12 | MIT |
| @vitest/mocker | 4.1.12 | MIT |
| @vitest/pretty-format | 4.1.12 | MIT |
| @vitest/runner | 4.1.12 | MIT |
| @vitest/snapshot | 4.1.12 | MIT |
| @vitest/spy | 4.1.12 | MIT |
| @vitest/utils | 4.1.12 | MIT |
| agent-base | 7.1.4 | MIT |
| assertion-error | 2.0.1 | MIT |
| baseline-browser-mapping | 2.11.18 | Apache-2.0 |
| browserslist | 4.28.8 | MIT |
| caniuse-lite | 1.0.30001809 | CC-BY-4.0 |
| chai | 6.3.0 | MIT |
| convert-source-map | 2.0.0 | MIT |
| cssstyle | 4.6.0 | MIT |
| data-urls | 5.0.0 | MIT |
| electron-to-chromium | 1.5.412 | ISC |
| entities | 6.0.1 | BSD-2-Clause |
| es-module-lexer | 2.3.2 | MIT |
| esbuild | 0.25.12 | MIT |
| escalade | 3.2.0 | MIT |
| estree-walker | 3.0.3 | MIT |
| expect-type | 1.4.0 | Apache-2.0 |
| fdir | 6.5.0 | MIT |
| fsevents | 2.3.3 | MIT |
| gensync | 1.0.0-beta.2 | MIT |
| html-encoding-sniffer | 4.0.0 | MIT |
| http-proxy-agent | 7.0.2 | MIT |
| https-proxy-agent | 7.0.6 | MIT |
| iconv-lite | 0.6.3 | MIT |
| is-potential-custom-element-name | 1.0.1 | MIT |
| jsdom | 26.1.0 | MIT |
| jsesc | 3.1.0 | MIT |
| json5 | 2.2.3 | MIT |
| lru-cache | 10.4.3 | ISC |
| lru-cache | 5.1.1 | ISC |
| magic-string | 0.30.21 | MIT |
| nanoid | 3.3.18 | MIT |
| node-releases | 2.0.53 | MIT |
| nwsapi | 2.2.24 | MIT |
| obug | 2.1.4 | MIT |
| parse5 | 7.3.0 | MIT |
| pathe | 2.0.3 | MIT |
| picocolors | 1.1.1 | ISC |
| picomatch | 4.0.5 | MIT |
| postcss | 8.5.26 | MIT |
| punycode | 2.3.1 | MIT |
| react-refresh | 0.17.0 | MIT |
| rollup | 4.62.5 | MIT |
| rrweb-cssom | 0.8.0 | MIT |
| safer-buffer | 2.1.2 | MIT |
| saxes | 6.0.0 | ISC |
| semver | 6.3.1 | ISC |
| siginfo | 2.0.0 | ISC |
| source-map-js | 1.2.4 | BSD-3-Clause |
| stackback | 0.0.2 | MIT |
| std-env | 4.2.0 | MIT |
| symbol-tree | 3.2.4 | MIT |
| tinybench | 2.9.0 | MIT |
| tinyexec | 1.3.0 | MIT |
| tinyglobby | 0.2.17 | MIT |
| tinyrainbow | 3.2.0 | MIT |
| tldts | 6.1.86 | MIT |
| tldts-core | 6.1.86 | MIT |
| tough-cookie | 5.1.2 | BSD-3-Clause |
| tr46 | 5.1.1 | MIT |
| typescript | 7.0.2 | Apache-2.0 |
| undici-types | 8.9.0 | MIT |
| update-browserslist-db | 1.3.1 | MIT |
| vite | 6.4.6 | MIT |
| vitest | 4.1.12 | MIT |
| w3c-xmlserializer | 5.0.0 | MIT |
| webidl-conversions | 7.0.0 | BSD-2-Clause |
| whatwg-encoding | 3.1.1 | MIT |
| whatwg-mimetype | 4.0.0 | MIT |
| whatwg-url | 14.2.0 | MIT |
| why-is-node-running | 2.3.0 | MIT |
| ws | 8.21.3 | MIT |
| xml-name-validator | 5.0.0 | Apache-2.0 |
| xmlchars | 2.2.0 | MIT |
| yallist | 3.1.1 | ISC |

### B3. Tools

| Tool | Used for | Licence |
|---|---|---|
| Python 3.13 (3.10+ locally) | Runs the API, engine, tests and scripts. On Lambda, AWS provides the runtime. | PSF-2.0 |
| Node.js 20+ and npm | Build and test the web app | Node.js: MIT (bundled components under their own licences); npm: Artistic-2.0 |
| AWS CLI v2 | Deploy and clean up | Apache-2.0 |
| Amazon Linux 2023 (CodeBuild image `aws/codebuild/amazonlinux-x86_64-standard:5.0`) | Builds the layer | Per package; the packages copied into the layer are in A3 |
| Homebrew `pango` (optional, local) | The PDF renderer when running locally on macOS | LGPL-2.0-or-later (and its dependencies' licences) |

The AWS services the product runs on (Lambda, API Gateway, S3, DynamoDB, Cognito, CloudFront, KMS, Bedrock,
CloudWatch, CodeBuild) are used under the AWS Customer Agreement, not open-source licences.
