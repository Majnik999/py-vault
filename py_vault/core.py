import json
from pathlib import Path
import keyring
from cryptography.fernet import Fernet
import pyperclip

SERVICE_NAME = "local_py-vault"
ACCOUNT_NAME = "vault_key"
VAULT_DIR = Path.home() / ".py-vault"
VAULT_FILE = VAULT_DIR / "vault.enc"

def _get_cipher() -> Fernet:
    """
    Retrieve the encryption key from the system keyring and create a Fernet cipher object.
    If the key does not exist, generate a new one and store it in the keyring.
    """
    
    key = keyring.get_password(SERVICE_NAME, ACCOUNT_NAME)
    
    if not key:
        # Generate a new key and store it in the keyring
        key = Fernet.generate_key().decode()
        keyring.set_password(SERVICE_NAME, ACCOUNT_NAME, key)
    return Fernet(key.encode())

def _load_all() -> dict:
    """
    Load all secrets from the encrypted vault file.
    """
    
    if not VAULT_FILE.exists():
        return {}
    
    cipher = _get_cipher()
    
    return json.loads(cipher.decrypt(VAULT_FILE.read_bytes()).decode())

def _save_all(data: dict) -> None:
    """
    Save all secrets to the encrypted vault file.
    """
    
    VAULT_DIR.mkdir(parents=True, exist_ok=True)
    cipher = _get_cipher()
    VAULT_FILE.write_bytes(cipher.encrypt(json.dumps(data).encode()))
    
def _copy_to_clipboard(value: str) -> bool:
    try:
        pyperclip.copy(value)
        return False
    except Exception:
        return True

def set_key(name: str, value: str) -> None:
    """
    Set a secret in the vault.
    """
    
    data = _load_all()
    data[name] = value
    _save_all(data)

def get_key(name: str, default=None) -> str | None:
    """
    Get a secret from the vault.
    """
    
    return _load_all().get(name, default)

def delete_key(name: str) -> bool:
    """
    Delete a secret from the vault.
    """
    
    data = _load_all()
    if name in data:
        del data[name]
        _save_all(data)
        return True
    return False

def list_keys() -> list[str]:
    return sorted(_load_all().keys())