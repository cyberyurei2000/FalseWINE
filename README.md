# FalseWINE

A wine frontend and launcher based on prefixes for Linux and FreeBSD.

> NOTE: FalseWINE was made for a specific use case I had, and I decided to release it to the public "as-is" under
> an open-source license. **No support, bug reports, feature requests, or PRs.**

![Screenshot](./docs/assets/screenshot.webp)

## Compatibility

This application only supports the following OSes:

- Linux
- FreeBSD (version 15 or above)

## Setup

Add the directory containing your wine prefixes (and the prefix entries) to your configuration file, which can be done by
the **Edit configuration file** option in the menubar or create `config.yaml` in the same directory as the executable.

```yaml
prefix_path: ~/.local/share/wine/
prefixes:
- name: 'Prefix1'
  desc: 'Description for prefix1.'
- name: 'Prefix2'
  desc: 'Description for prefix2.'
disable_case_sen: true
```

> NOTE: For now, this application does not support XDG directory structure, since it was made to be portable.

After, select your prefix in the table.

In the **Options** tab, set the executable path in the **Application** field that you want to run. You can also save
executable paths to appear in the dropdown menu of the field by just adding the paths in the configuration file:

```yaml
shortcuts:
- path: 'explorer.exe'
- path: 'wineconsole'
- path: 'winecfg'
- path: 'C:\windows\notepad.exe'
```

Then you can select the mode which you want to run the executable (64-bit or 32-bit) in the **Mode** option.

Finally, click the **Run** button.

## License

This project is licensed under the __BSD 3-Clause License__ - See the [LICENSE](./LICENSE) file for more details.
