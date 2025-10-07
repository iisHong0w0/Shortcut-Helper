# -*- coding: utf-8 -*-
"""
最近執行快捷鍵記錄模組
"""

import json
import os
from datetime import datetime

RECENT_FILE = 'recent_shortcuts.json'
MAX_RECENT = 5


def load_recent():
    """載入最近執行記錄"""
    if not os.path.exists(RECENT_FILE):
        return []
    
    try:
        with open(RECENT_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception as e:
        print(f"載入最近執行記錄失敗: {e}")
        return []


def save_recent(recent_list):
    """儲存最近執行記錄"""
    try:
        with open(RECENT_FILE, 'w', encoding='utf-8') as f:
            json.dump(recent_list, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"儲存最近執行記錄失敗: {e}")
        return False


def _make_key(shortcut):
    action_zh = shortcut.get('action_zh', '')
    action_en = shortcut.get('action_en', '')
    exec_type = shortcut.get('exec_type', 'keys')
    exec_value = shortcut.get('exec_value', '')
    keys = shortcut.get('keys', [])
    return (tuple(keys), action_zh, action_en, exec_type, exec_value)


def add_recent(shortcut):
    """添加執行記錄"""
    recent = load_recent()

    item = {
        'keys': shortcut.get('keys', []),
        'action_zh': shortcut.get('action_zh', ''),
        'action_en': shortcut.get('action_en', ''),
        'exec_type': shortcut.get('exec_type', 'keys'),
        'exec_value': shortcut.get('exec_value', ''),
        'custom': shortcut.get('custom', False),
        'primary_key': shortcut.get('primary_key', ''),
        'timestamp': datetime.now().isoformat()
    }

    key = _make_key(item)
    recent = [r for r in recent if _make_key(r) != key]

    recent.insert(0, item)
    recent = recent[:MAX_RECENT]

    save_recent(recent)
    return recent


def get_recent():
    """獲取最近執行記錄"""
    recent = load_recent()
    recent.sort(key=lambda r: r.get('timestamp', ''), reverse=True)
    return recent[:MAX_RECENT]


def clear_recent():
    """清空最近執行記錄"""
    return save_recent([])

