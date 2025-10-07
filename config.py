# -*- coding: utf-8 -*-
"""
配置管理模組
"""

import json
import os

CONFIG_FILE = 'config.json'

DEFAULT_CONFIG = {
    'language': 'zh',  # 'zh' 或 'en'
    'trigger_mode': 'hold',  # 'hold' 或 'toggle'
    'transparency': 95,  # 0-100
    'hold_time': 300,  # 毫秒
    'theme_mode': 'dark',  # 'dark' 或 'light'
}

class Config:
    def __init__(self):
        self.config = DEFAULT_CONFIG.copy()
        self.load()
    
    def load(self):
        """載入配置"""
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    self.config.update(loaded_config)
        except Exception as e:
            print(f"載入配置時出錯: {e}")
    
    def save(self):
        """儲存配置"""
        try:
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"儲存配置時出錯: {e}")
            return False
    
    def get(self, key, default=None):
        """取得配置值"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """設定配置值"""
        self.config[key] = value
    
    def reset(self):
        """重設為預設配置"""
        self.config = DEFAULT_CONFIG.copy()
        self.save()

# 全域配置實例
config = Config()

