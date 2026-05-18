import configparser

from pathlib import Path

_cfg_file_dir = 'config'
_cfg_filename = 'config_tests.ini'

_config = configparser.ConfigParser()
_BASE_DIR = Path(__file__).resolve().parent.parent
_CONFIG_FILE = _BASE_DIR / _cfg_file_dir / _cfg_filename
_config.read(_CONFIG_FILE)


def get_indicators_url() -> str:
    return _config['indicators']['url']
