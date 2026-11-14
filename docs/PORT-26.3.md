# NeoForge 26.3

Minecraft 26.3, NeoForge 26.3.0.101 and Java 25. The version remains 1.0.0+26.3-port.3. The source baseline is 3918a7011306c1131a57951e898a7b8d474f1c2c. Build against the matching Complicated Bees 3.6.2 port.6 jar with cbJar.

| System | Native implementation | Status and evidence |
|---|---|---|
| Extractor and imprinter inventories | The base mod's owned item views and combined storage | Adapted; native automation, rollback, slot order and filters exercised |
| Menus | Native copied machine slots | Adapted; existing sample/template acceptance rules retained |
| Recycling | Native cooking codec with the existing optional 200-tick default | Adapted; both bundled recipes retain their values and all twelve recipes decode |
| Genetic data and machine behavior | Existing shared genome, template, processing and persistence logic | Implemented; the functional fixture passes 130 assertions |
| Loot and metadata | Native block loot conditions/paths, required bee dependency and icon metadata | Adapted; source and art retained |
| Client presentation and optional viewers | Matching target pins and shared presentation code | Compiles; connected client and optional-viewer runtime remain unverified |

Three owned GameTests plus one vanilla test pass. The functional test reuses the existing server fixture and checks bee/genetic-machine processing, templates, codecs, native automation, save/load, world generation and multiblock assembly/deconstruction. Test code and resources remain in a separate source set and are excluded from ordinary jars.

Use mcTarget=26.3 and cbJar for build/runGameTestServer. Shared production Java remains unchanged; physical target overlays replace only the relevant source files. The combined dedicated-server result, exact source revision and SHA-256 are recorded beside the accepted jar. No installation or publication is implied.
