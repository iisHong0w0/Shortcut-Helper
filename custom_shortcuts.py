# -*- coding: utf-8 -*-
"""
自定義快捷鍵管理模組
支援用戶添加、刪除、編輯自定義快捷鍵，並允許覆寫/停用預設快捷鍵
"""

import json
import os
import copy

CUSTOM_SHORTCUTS_FILE = 'custom_shortcuts.json'

DEFAULT_STORAGE = {
    'custom': {},   # {key: [shortcut, ...]}
    'deleted': []   # [{'key': key, 'keys': [...]}]
}


def normalize_key_name(name):
    """將按鍵名稱標準化，允許大小寫混用"""
    if not isinstance(name, str):
        return name
    trimmed = name.strip()
    return trimmed.upper() if len(trimmed) == 1 else trimmed


def normalize_keys(keys):
    """對按鍵列表進行標準化"""
    return [normalize_key_name(k) for k in (keys or [])]


def load_storage():
    """載入儲存資料，並確保資料結構與大小寫正規化"""
    if not os.path.exists(CUSTOM_SHORTCUTS_FILE):
        return copy.deepcopy(DEFAULT_STORAGE)
    try:
        with open(CUSTOM_SHORTCUTS_FILE, 'r', encoding='utf-8') as f:
            raw = json.load(f)
    except Exception as e:
        print(f"載入自定義快捷鍵失敗: {e}")
        return copy.deepcopy(DEFAULT_STORAGE)

    if not isinstance(raw, dict) or 'custom' not in raw:
        raw = {'custom': raw if isinstance(raw, dict) else {}, 'deleted': []}

    storage = {'custom': {}, 'deleted': []}

    # 正規化自定義快捷鍵
    for key, shortcut_list in raw.get('custom', {}).items():
        normalized_key = normalize_key_name(key)
        storage['custom'].setdefault(normalized_key, [])
        for shortcut in shortcut_list or []:
            if not isinstance(shortcut, dict):
                continue
            sc = {
                'keys': normalize_keys(shortcut.get('keys', [])),
                'action_zh': shortcut.get('action_zh', ''),
                'action_en': shortcut.get('action_en', ''),
                'exec_type': shortcut.get('exec_type', 'keys'),
                'exec_value': shortcut.get('exec_value', ''),
                'custom': True,
                'primary_key': shortcut.get('primary_key', normalized_key)
            }
            storage['custom'][normalized_key].append(sc)

    # 正規化刪除紀錄
    for item in raw.get('deleted', []):
        if not isinstance(item, dict):
            continue
        storage['deleted'].append({
            'key': normalize_key_name(item.get('key')),
            'keys': normalize_keys(item.get('keys', []))
        })

    return storage


def save_storage(storage):
    """儲存資料至檔案"""
    serializable = {'custom': {}, 'deleted': []}

    for key, shortcut_list in storage.get('custom', {}).items():
        normalized_key = normalize_key_name(key)
        serializable['custom'][normalized_key] = []
        for shortcut in shortcut_list:
            serializable['custom'][normalized_key].append({
                'keys': normalize_keys(shortcut.get('keys', [])),
                'action_zh': shortcut.get('action_zh', ''),
                'action_en': shortcut.get('action_en', ''),
                'exec_type': shortcut.get('exec_type', 'keys'),
                'exec_value': shortcut.get('exec_value', ''),
                'primary_key': shortcut.get('primary_key', normalized_key),
                'custom': True
            })

    for item in storage.get('deleted', []):
        serializable['deleted'].append({
            'key': normalize_key_name(item.get('key')),
            'keys': normalize_keys(item.get('keys', []))
        })

    try:
        with open(CUSTOM_SHORTCUTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(serializable, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"儲存自定義快捷鍵失敗: {e}")
        return False


def _is_same_shortcut(shortcut_a, keys_b, action_zh, action_en, exec_type, exec_value):
    return (
        normalize_keys(shortcut_a.get('keys', [])) == keys_b and
        shortcut_a.get('action_zh', '') == action_zh and
        shortcut_a.get('action_en', '') == action_en and
        shortcut_a.get('exec_type', 'keys') == exec_type and
        shortcut_a.get('exec_value', '') == exec_value
    )


def add_custom_shortcut(key, keys, action_zh, action_en, exec_type, exec_value):
    storage = load_storage()
    custom_map = storage['custom']

    key = normalize_key_name(key)
    keys = normalize_keys(keys)

    custom_map.setdefault(key, [])
    for shortcut in custom_map[key]:
        if normalize_keys(shortcut.get('keys', [])) == keys:
            return False, "此快捷鍵組合已存在"

    custom_map[key].append({
        'keys': keys,
        'action_zh': action_zh,
        'action_en': action_en,
        'exec_type': exec_type,
        'exec_value': exec_value,
        'custom': True,
        'primary_key': key
    })

    storage['custom'] = custom_map
    if save_storage(storage):
        return True, "添加成功"
    return False, "儲存失敗"


def delete_custom_shortcut(key, keys, source='custom'):
    storage = load_storage()
    key = normalize_key_name(key)
    keys = normalize_keys(keys)

    if source == 'builtin':
        deleted = storage['deleted']
        if any(item['key'] == key and item['keys'] == keys for item in deleted):
            return False, "此快捷鍵已停用"
        deleted.append({'key': key, 'keys': keys})
        storage['deleted'] = deleted
        message = "已停用預設快捷鍵"
    else:
        custom_map = storage['custom']
        if key not in custom_map:
            return False, "找不到此按鍵"
        original_count = len(custom_map[key])
        custom_map[key] = [s for s in custom_map[key] if normalize_keys(s.get('keys', [])) != keys]
        if len(custom_map[key]) == original_count:
            return False, "找不到此快捷鍵組合"
        if not custom_map[key]:
            del custom_map[key]
        storage['custom'] = custom_map
        message = "刪除成功"

    if save_storage(storage):
        return True, message
    return False, "儲存失敗"


def update_custom_shortcut(old_key, old_keys, new_primary_key, new_keys, action_zh, action_en, exec_type, exec_value, source='custom'):
    storage = load_storage()
    custom_map = storage['custom']
    deleted = storage['deleted']

    old_key = normalize_key_name(old_key)
    old_keys = normalize_keys(old_keys)
    new_primary_key = normalize_key_name(new_primary_key)
    new_keys = normalize_keys(new_keys)

    if source == 'custom':
        if old_key not in custom_map:
            return False, "找不到此按鍵"
        removed = False
        for idx, shortcut in enumerate(custom_map[old_key]):
            if normalize_keys(shortcut.get('keys', [])) == old_keys:
                del custom_map[old_key][idx]
                removed = True
                break
        if not removed:
            return False, "找不到此快捷鍵組合"
        if not custom_map[old_key]:
            del custom_map[old_key]
    else:
        if not any(item['key'] == old_key and item['keys'] == old_keys for item in deleted):
            deleted.append({'key': old_key, 'keys': old_keys})
        storage['deleted'] = deleted

    custom_map.setdefault(new_primary_key, [])
    for shortcut in custom_map[new_primary_key]:
        if normalize_keys(shortcut.get('keys', [])) == new_keys:
            return False, "此快捷鍵組合已存在"

    custom_map[new_primary_key].append({
        'keys': new_keys,
        'action_zh': action_zh,
        'action_en': action_en,
        'exec_type': exec_type,
        'exec_value': exec_value,
        'custom': True,
        'primary_key': new_primary_key
    })

    storage['custom'] = custom_map
    if save_storage(storage):
        return True, "更新成功"
    return False, "儲存失敗"


def get_all_custom_shortcuts():
    """取得管理介面使用的快捷鍵列表（包含預設與自訂）"""
    storage = load_storage()
    custom_map = storage['custom']
    deleted = storage['deleted']

    results = []

    from shortcuts_data import BUILTIN_SHORTCUTS_DATA  # 避免循環引用

    def is_deleted(key, keys):
        return any(item['key'] == key and item['keys'] == keys for item in deleted)

    for key, shortcut_list in BUILTIN_SHORTCUTS_DATA.items():
        normalized_key = normalize_key_name(key)
        for shortcut in shortcut_list:
            keys = normalize_keys(shortcut.get('keys', []))
            if is_deleted(normalized_key, keys):
                continue
            results.append({
                'key': normalized_key,
                'keys': keys,
                'action_zh': shortcut.get('action_zh', ''),
                'action_en': shortcut.get('action_en', ''),
                'exec_type': shortcut.get('exec_type', 'keys'),
                'exec_value': shortcut.get('exec_value', ''),
                'source': 'builtin'
            })

    for key, shortcut_list in custom_map.items():
        for shortcut in shortcut_list:
            results.append({
                'key': normalize_key_name(key),
                'keys': normalize_keys(shortcut.get('keys', [])),
                'action_zh': shortcut.get('action_zh', ''),
                'action_en': shortcut.get('action_en', ''),
                'exec_type': shortcut.get('exec_type', 'keys'),
                'exec_value': shortcut.get('exec_value', ''),
                'source': 'custom'
            })

    return results


def merge_shortcuts_with_custom(builtin_shortcuts):
    """合併內建和自定義快捷鍵，並套用刪除/覆寫邏輯"""
    storage = load_storage()
    custom_map = storage['custom']
    deleted = storage['deleted']

    merged = copy.deepcopy(builtin_shortcuts)

    # 正規化內建快捷鍵
    normalized_keys_map = {}
    for key in list(merged.keys()):
        normalized_key = normalize_key_name(key)
        if normalized_key != key:
            merged[normalized_key] = merged.pop(key)
        normalized_keys_map.setdefault(normalized_key, merged[normalized_key])
        for shortcut in merged[normalized_key]:
            shortcut['keys'] = normalize_keys(shortcut.get('keys', []))
            shortcut.setdefault('action_zh', '')
            shortcut.setdefault('action_en', '')
            shortcut.setdefault('exec_type', 'keys')
            shortcut.setdefault('exec_value', '')
            shortcut['custom'] = False
            shortcut['primary_key'] = shortcut.get('primary_key', normalized_key)

    # 套用刪除列表
    for item in deleted:
        key = item['key']
        keys = item['keys']
        if key in merged:
            merged[key] = [s for s in merged[key] if normalize_keys(s.get('keys', [])) != keys]
            if not merged[key]:
                del merged[key]

    # 加入自定義快捷鍵，擴散到所有參與按鍵
    for primary_key, shortcut_list in custom_map.items():
        for shortcut in shortcut_list:
            shortcut_entry = {
                'keys': normalize_keys(shortcut.get('keys', [])),
                'action_zh': shortcut.get('action_zh', ''),
                'action_en': shortcut.get('action_en', ''),
                'exec_type': shortcut.get('exec_type', 'keys'),
                'exec_value': shortcut.get('exec_value', ''),
                'custom': True,
                'primary_key': shortcut.get('primary_key', primary_key)
            }
            for key_part in shortcut_entry['keys']:
                merged.setdefault(key_part, [])
                exists = any(
                    normalize_keys(existing.get('keys', [])) == shortcut_entry['keys'] and
                    existing.get('action_zh', '') == shortcut_entry['action_zh'] and
                    existing.get('action_en', '') == shortcut_entry['action_en'] and
                    existing.get('exec_type', 'keys') == shortcut_entry['exec_type'] and
                    existing.get('exec_value', '') == shortcut_entry['exec_value']
                    for existing in merged[key_part]
                )
                if not exists:
                    merged[key_part].append(dict(shortcut_entry))

    return merged

