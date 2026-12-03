# Britain final navigation and version check

Independent Codex read-only audit, 4 November 2026. This checks publication integrity and navigation, not a new historical-content review.

**Verdict: PASS.** All 33 current HTML files were checked: the course home, 16 reading chapters and 16 recall/reasoning companions. All 150 local references (including linked CSS/font assets and local fragments where applicable) resolve. The 224 external references were identified but not network-tested in this local-navigation audit.

All 32 published PDFs match their recorded build SHA-256 values, actual PDF page counts match both build metadata and the current course manifest, and all 32 published HTML files match their recorded build-source hashes. All 31 separately staged final PDFs match the published copies byte for byte. Chapter 01 reading was built in its published location, so it is checked against its build hash rather than a separate staged copy.

The course home lists the correct reading PDF link and page count for every chapter. The manifest contains 16 reviewed chapters, each with Complete essay-plan walkthrough v1.2.0 companions. Verified totals: **278 reading pages + 197 companion pages = 475 pages**.

## Exact scope

- `04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html`
- All reading HTML/PDF/build metadata files named in `work/history-course-redesign/course_manifest.json`, chapters 01–16.
- `01 - Recall and reasoning.html` through `16 - Recall and reasoning.html`, corresponding PDFs and build metadata.
- Reading staged PDFs in `release-candidates/02` through `release-candidates/16`; chapter 01 reading build record.
- Companion staged PDFs in `companion-revisions/01` through `companion-revisions/09` and `release-candidates/10` through `release-candidates/16`.

## PDF identity record

| Chapter | Type | Pages | SHA-256 |
|---|---|---:|---|
| 01 | reading | 19 | `32e3571dbd54602d9278e27fb66abefdcdbb31b3ddc42b702a87fb2caa0281dd` |
| 01 | companion | 12 | `68e7d02e827c8125a2e4d223448fb5239d79a1d1a6d4bd3bf155eb0983cb5d46` |
| 02 | reading | 15 | `e60d7b509e97a88545f22d23c9521c8c60b7390a7ee26b6d4e2b5b23e87bfe6f` |
| 02 | companion | 11 | `d46a0ead795036ebef2c5e5b06290d105e6ace48df15e0ecf18e9979b53dba75` |
| 03 | reading | 15 | `ecd6d5c4349751819daed33d9f5c611a2861aeb1ac29970e47723db291cda881` |
| 03 | companion | 9 | `a31295aa11a0469b4c1a83543406a4a5b74beacdc6c1e97595f4c61f7c9ebed8` |
| 04 | reading | 14 | `8e4cd440fcf47b39f921d261bbf7e376f4984c24fcfe84eaab860ffd11401e31` |
| 04 | companion | 10 | `4e40cb6f8af868a9ee57463c174466173b3a094c699fe727f2948bf297c9b1ac` |
| 05 | reading | 15 | `09094731e6bbbf2ffcdfedc99de96d4dc73bc2532bc52d5dbd986e97a9d7b07f` |
| 05 | companion | 14 | `b950a3608fc55b4c572a5ea891cac1d81af9f72ba3f960013a0cf751eccdc1a1` |
| 06 | reading | 18 | `d32dfc0e8c4611b421169784cb47827ca43e52e15c0831c72de36f4502a1a988` |
| 06 | companion | 11 | `cecdda01418264bb58ad54f6b52acf97d8fb3c04e3a10144f6e91dea5b09d064` |
| 07 | reading | 19 | `e60af97d6f740f87acb30a7090df9e43091de5590eba9f1ff78a4c08c168d123` |
| 07 | companion | 11 | `f0aa0c9bb9eacdf8826664c94e801000fd75386630fd736c45b760372f444561` |
| 08 | reading | 15 | `e79f5093085a4367fe74372b5040437ec619b17d3c04442346989e694f2717f2` |
| 08 | companion | 11 | `edf5841426e7022b9892b9660c5ede63efe7c535c6ba32108d142de37cfc4623` |
| 09 | reading | 24 | `ab137e4b3856c19876c2c973e28fee08ecb2a2f1a692e5df7723d94332c550e5` |
| 09 | companion | 14 | `d7287512df63c3e8d18758fe18998609227f18bdc3a24d80f52f44f2a33bdd9f` |
| 10 | reading | 17 | `6b453bab596278f0e04ff19f8c859a9313271ae01c8465c58b31d0cefb280783` |
| 10 | companion | 15 | `a18b468a21e2397266080946cd00809ee3cc0b968e0cfc37d89b0cbafe2a34ec` |
| 11 | reading | 19 | `a291ef3c29b635964ab509d1cc5e2ead9c231a39afd82a9fb284e38100e8ec7e` |
| 11 | companion | 15 | `f5a3bca15965b1b6a866a0d253fa7eb14e114087dea6a3996f4a8b24b54f5df4` |
| 12 | reading | 18 | `9d06c2c66a32fda78c7bc7d846e12d96e8e557a66ddcd44605fcb8af4cacdc84` |
| 12 | companion | 14 | `20f339aca379fdabb3c8826245abf897f7f66956d049d2fcb58b1f83f2334010` |
| 13 | reading | 17 | `4a5e52c18e849db9df96bd920239927658a14a666b59e889294638fb14ee13f9` |
| 13 | companion | 16 | `231f50be03e6e855f1b46874d0c9bcb22860c6528fe71e6f8d708694e5d1f15a` |
| 14 | reading | 16 | `0d8957cd358837d6845473d5ea8ed3665aa94769161b6a4e7b1140ad75107a1d` |
| 14 | companion | 11 | `3468a2c37551cc861a87470169712ffd5700e8ee327a517bedad0abc35156721` |
| 15 | reading | 15 | `7cde03c507539b1e0e3d83e4558511b8b6fffb45950daca7cf41a06111990f4a` |
| 15 | companion | 11 | `88b1cd872443620140e92d45bb11f5a8ddba680dbb63188a2ffd564f14c70054` |
| 16 | reading | 22 | `444f8628d215c21dbb1a60788663155e8f4a56f392f06ae8a168d6921a4619ba` |
| 16 | companion | 12 | `19491ba2d293beabd9eecfcb920aa04b51f4548817cc411bceed66df2a8a8d89` |

No course sources, published assets, manifest or build metadata were modified. Machine-readable per-reference and per-PDF checks are recorded in `BRITAIN-FINAL-NAVIGATION-VERSION-CHECK.json`. The separate chapter visual/content reports remain the authority for their respective review scopes.
