# SaveTinker editor template

Template for a repository of [SaveTinker](https://github.com/mrissaoussama/SaveTinker) editors. API:
[docs/editors.md](https://github.com/mrissaoussama/SaveTinker/blob/main/docs/editors.md). More examples:
[savetinker-editors](https://github.com/mrissaoussama/savetinker-editors).

| Folder | |
|---|---|
| `editors/my-game` | Minimal editor |
| `editors/my-pc-game` | PC game with an Unreal save (`st.gvas`) |
| `editors/feature-tour` | Every widget and API call |
| `samples/*/make_sample.py` | Writes a test save for the matching editor into `samples/<editor>/save/` |

## savetinker-cli

- Windows: `savetinker-cli.exe` is in `SaveTinker-windows.zip` on the
  [releases page](https://github.com/mrissaoussama/SaveTinker/releases).
- Linux and macOS: build SaveTinker from source with CMake. `scripts/build.sh pc` puts the CLI in `build/pc/tools/cli/`.

```sh
python samples/my-game/make_sample.py
savetinker-cli run editors/my-game samples/my-game/save --set Player/Money=2000
python samples/feature-tour/make_sample.py
savetinker-cli run editors/feature-tour samples/feature-tour/save --game-version 1.0.5
savetinker-cli validate editors/*
savetinker-cli pack editors repo --name "My editors" --maintainer yourname
```

`pack` writes `repo/editors/<id>-<version>.zip` and `repo/repo.json`. It does not delete zips of older versions:
remove the ones `repo.json` no longer lists before you commit.

Shared code goes in a library (`"kind": "library"`) listed in `"dependencies"`. savetinker-editors has ready ones
for JSON, INI, MessagePack, protobuf, BinaryFormatter, pickle and Godot.

To publish: commit `repo/`, make the repository public, and add
`https://raw.githubusercontent.com/<you>/<repo>/main/repo/repo.json` in SaveTinker's Repositories tab.
