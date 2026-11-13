# NeoForge 26.3

This target starts from 3918a7011306c1131a57951e898a7b8d474f1c2c and retains the matching 26.2 source version and gameplay data. NeoForge is pinned to 26.3.0.101 and Java 25. The 26.2 overlays are copied only where this project uses overlays; shared gameplay sources remain shared. No tuning value, asset or stable ID was changed.

The base Complicated Bees dependency is the coordinator’s committed port.6, which already contains the secret-nest discovery fix. Uncommitted branding in the live checkouts is not imported. Genetic Industry keeps port.3; Trees keeps 0.2.0-shapes.3.

The new runGameTestServer configuration loads a separate verification mod for registry, English-name, item-model and decoded-recipe checks. Ordinary jars exclude that source set. Existing validation harnesses remain separate. Compile, GameTests and the combined dedicated-server check are pending. Nothing is installed or uploaded.

Minecraft’s embedded 26.3 version metadata declares resource format 97.1 and data format 121.0; the Trees pack range covers both.
