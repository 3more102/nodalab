import json
from pathlib import Path

import pytest

from nodalab.subcircuit_manager import SubcircuitManager


@pytest.fixture
def manager(tmp_path):
    library = SubcircuitManager(str(tmp_path / 'installed'))
    library.user_dir = str(tmp_path / 'user')
    return library


@pytest.mark.parametrize('names', [('Amplifier+', 'Amplifier!'), ('測定', '測試')])
def test_filename_collision_does_not_replace_other_circuit(manager, names):
    first, second = ({'name': name, 'ports': [port]}
                     for name, port in zip(names, ['in', 'out']))
    original = Path(manager.save(first))
    before = original.read_bytes()
    other = manager.save(second, overwrite=False)
    assert other and Path(other) != original
    assert original.read_bytes() == before
    manager.refresh()
    assert [manager.get(name) for name in names] == [first, second]
    assert manager.save(second, overwrite=False) is None
    updated = {**second, 'ports': ['in', 'out']}
    assert manager.save(updated) == other
    assert original.read_bytes() == before
    manager.refresh()
    assert manager.get(second['name']) == updated


def test_existing_colliding_name_keeps_its_path_after_earlier_slot_is_removed(manager):
    first = {'name': 'Filter+'}
    second = {'name': 'Filter!'}
    original = Path(manager.save(first))
    collision = Path(manager.save(second))
    assert collision != original
    original.unlink()
    manager.refresh()
    updated = {**second, 'ports': ['out']}
    assert manager.save(updated) == str(collision)
    assert not original.exists()
    assert json.loads(collision.read_text(encoding='utf-8')) == updated


def test_normal_save_keeps_original_filename_and_overwrite_option(manager):
    original = {'name': 'RC_Stage', 'ports': ['in']}
    path = Path(manager.save(original))
    assert path.name == 'RC_Stage.sub.json'
    assert manager.save({**original, 'ports': []}, overwrite=False) is None
    assert json.loads(path.read_text(encoding='utf-8')) == original
    updated = {**original, 'ports': ['in', 'out']}
    assert manager.save(updated) == str(path)
    manager.refresh()
    assert manager.get('RC_Stage') == updated
