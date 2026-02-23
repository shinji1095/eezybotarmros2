import importlib.util
from pathlib import Path

import eezybotarm.msg


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_message_import():
    msg = eezybotarm.msg.MotorsArray()
    msg.data = [1.0, 2.0, 3.0]
    assert len(msg.data) == 3


def test_launch_generate_descriptions():
    repo_root = Path(__file__).resolve().parents[1]
    launch_files = [
        repo_root / "launch/rviz1.launch.py",
        repo_root / "launch/rviz2.launch.py",
        repo_root / "launch/rosserial.launch.py",
        repo_root / "launch/ntdb_mk2.launch.py",
    ]
    for launch_file in launch_files:
        module = load_module(launch_file)
        desc = module.generate_launch_description()
        assert desc is not None
