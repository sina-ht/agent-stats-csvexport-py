# Introduction

If you are not an Ingress agent, you don't need this project.

This script exports your Agent Stats history into a CSV file via the public API.
The web interface limits the number of rows that can be exported, but with
this script you can download your entire history.
An API key is required – it can be obtained from the Agent Stats website
(Preferences → API).

---

## Features

- **Full history export** – no row limit.
- **Custom delimiter** – default is a tab (`\t`), but you can choose any
  separator via the `-d/--delimiter` flag.
- **Simple usage** – run the script once and it writes `history.csv`
  in the same directory.
- **Version flag** – `-V/--version` prints the current script version
  and exits.
- **Cross‑platform** – uses a shebang (`#!/usr/bin/env python`) so it can be
  executed directly on Unix/macOS. On Windows, run `python history.py`.

---

## License

SPDX-License-Identifier: GPL-2.0-only

This file is part of agent-stats-csvexport.

agent-stats-csvexport is free software; you can redistribute it and/or
modify it under the terms of the GNU General Public License version 2 as
published by the Free Software Foundation.

agent-stats-csvexport is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General License for
more details.

You should have received a copy of the GNU General Public License along
with this program.  If not, see http://www.gnu.org/licenses/.

---

## Requirements

- Python 3.11+ (tested with 3.11.13)
- `requests` library

```bash
$ pip install requests
```

---

## Usage

1. **Get an API key**
   Visit the Agent Stats website → Preferences → *Generate API Key*.
   Copy the key and paste it into `history.py`:

   ```python
   # history.py
   ...
   # API key – replace with your real key
   API_KEY = "key-here"
   ```

2. **Run the script**

   ```bash
   $ ./history.py
   ```

   or, on Windows:

   ```cmd
   > python history.py
   ```

   The script writes `history.csv` in the script’s directory.

3. **Optional flags**

   *Change the delimiter* (comma, semicolon, etc.):

   ```bash
   $ ./history.py -d ","
   ```

   *Show version*:

   ```bash
   $ ./history.py -V
   20260310
   ```

4. **Result**
   After a successful run you’ll see:

   ```bash
   History exported to /path/to/history.csv
   ```

   Open the file with your favourite spreadsheet program or a text editor.

---
