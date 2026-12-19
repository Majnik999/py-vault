# py-vault

A local encrypted vault for storing and retrieving API keys from the command line.
The encryption key is stored in your system keyring; encrypted vault data is saved
to `~/.py-vault/vault.enc`.

## Install

From the project directory:

```bash
python -m pip install .
```

Requires Python 3.10 or later.

## Usage

Store a key. If you omit the value, `pyvault` prompts for it without echoing it:

```bash
pyvault set github
pyvault set github YOUR_API_KEY
```

Retrieve a key (copies it to the clipboard by default):

```bash
pyvault get github
```

Print a key instead of copying it:

```bash
pyvault get github --no-copy
```

List stored key names:

```bash
pyvault list
```

Delete a key:

```bash
pyvault delete github
```

## Python API

```python
from py_vault import get_key, set_key, delete_key, list_keys

set_key("github", "YOUR_API_KEY")
key = get_key("github")
names = list_keys()
delete_key("github")
```
