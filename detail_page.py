# -*- coding: utf-8 -*-
"""
快捷鍵詳細頁面模組
"""

import tkinter as tk
from tkinter import messagebox
import math
import ctypes
import time
from shortcuts_data import get_all_shortcuts_with_key
from localization import get_text
from config import config
from theme import get_color

# Windows API 常量
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

# 定義 SendInput 結構
class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", ctypes.c_ushort),
        ("wScan", ctypes.c_ushort),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_ulong),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", ctypes.c_ulong),
        ("wParamL", ctypes.c_ushort),
        ("wParamH", ctypes.c_ushort)
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("ki", KEYBDINPUT),
        ("mi", MOUSEINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", ctypes.c_ulong),
        ("union", INPUT_UNION)
    ]

class DetailPage:
    def __init__(self, master, key, on_back=None):
        self.master = master
        self.key = key
        self.on_back = on_back
        
        self.setup_ui()
    
    def setup_ui(self):
        """設置UI"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        # 主框架
        self.main_frame = tk.Frame(self.master, bg=get_color('bg_primary', theme_mode))
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 頂部工具列
        toolbar = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode), height=40)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        
        # 返回按鈕
        back_btn = tk.Button(
            toolbar,
            text='← ' + get_text('back', lang),
            command=self.on_back,
            font=('Microsoft JhengHei', 10),
            bg=get_color('btn_primary', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        back_btn.pack(side=tk.LEFT, padx=5)
        
        # 標題
        title_text = get_text('key_shortcuts', lang, key_name=self.key)
        title_label = tk.Label(
            toolbar,
            text=title_text,
            font=('Microsoft JhengHei', 14, 'bold'),
            bg=get_color('bg_primary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        title_label.pack(side=tk.LEFT, padx=20)
        
        # 快捷鍵列表容器
        self.create_shortcuts_list()
    
    def create_shortcuts_list(self):
        """創建快捷鍵列表（自適應多列佈局）"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        shortcuts = get_all_shortcuts_with_key(self.key)
        
        if not shortcuts:
            # 沒有快捷鍵
            no_shortcuts = tk.Label(
                self.main_frame,
                text=get_text('no_shortcuts', lang),
                font=('Microsoft JhengHei', 12),
                bg=get_color('bg_primary', theme_mode),
                fg=get_color('text_muted', theme_mode)
            )
            no_shortcuts.pack(pady=50)
            return
        
        # 創建可滾動的容器
        canvas = tk.Canvas(self.main_frame, bg=get_color('bg_primary', theme_mode), highlightthickness=0)
        scrollbar = tk.Scrollbar(self.main_frame, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=get_color('bg_primary', theme_mode))
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # 根據快捷鍵數量決定列數（自適應）
        num_shortcuts = len(shortcuts)
        if num_shortcuts <= 3:
            num_columns = 1  # 少於等於3個，單列
        elif num_shortcuts <= 8:
            num_columns = 2  # 4-8個，雙列
        else:
            num_columns = 3  # 9個以上，三列
        
        action_key = 'action_zh' if lang == 'zh' else 'action_en'
        
        # 使用 Grid 佈局顯示快捷鍵項目
        for index, shortcut in enumerate(shortcuts):
            row = index // num_columns
            col = index % num_columns
            
            self.create_shortcut_item_grid(
                scrollable_frame, 
                shortcut, 
                action_key,
                row,
                col
            )
        
        # 配置列權重，使其均勻分配空間
        for col in range(num_columns):
            scrollable_frame.grid_columnconfigure(col, weight=1, uniform="column")
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 綁定滑鼠滾輪事件
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind("<MouseWheel>", _on_mousewheel)
        canvas.bind("<Enter>", lambda e: canvas.focus_set())
    
    def create_shortcut_item_grid(self, parent, shortcut, action_key, row, col):
        """創建快捷鍵項目（Grid 佈局版本）"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        # 項目框架
        item_frame = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode), relief=tk.RAISED, borderwidth=1)
        item_frame.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
        
        # 內容容器
        content_frame = tk.Frame(item_frame, bg=get_color('bg_secondary', theme_mode))
        content_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
        
        # 快捷鍵組合顯示
        keys_frame = tk.Frame(content_frame, bg=get_color('bg_secondary', theme_mode))
        keys_frame.pack(anchor='center', pady=(0, 8))
        
        for i, key in enumerate(shortcut['keys']):
            # 按鍵標籤
            key_label = tk.Label(
                keys_frame,
                text=key,
                font=('Microsoft JhengHei', 10, 'bold'),
                bg=get_color('accent', theme_mode),
                fg='white',
                relief=tk.RAISED,
                borderwidth=2,
                padx=10,
                pady=5
            )
            key_label.pack(side=tk.LEFT, padx=2)
            
            # 加號
            if i < len(shortcut['keys']) - 1:
                plus_label = tk.Label(
                    keys_frame,
                    text='+',
                    font=('Microsoft JhengHei', 10, 'bold'),
                    bg=get_color('bg_secondary', theme_mode),
                    fg=get_color('text_primary', theme_mode)
                )
                plus_label.pack(side=tk.LEFT, padx=4)
        
        # 功能描述
        action_label = tk.Label(
            content_frame,
            text=shortcut[action_key],
            font=('Microsoft JhengHei', 11),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            anchor='center',
            wraplength=250  # 自動換行
        )
        action_label.pack(anchor='center', pady=(0, 8))
        
        # 執行按鈕
        execute_btn = tk.Button(
            content_frame,
            text='⚡ ' + get_text('execute', lang),
            command=lambda: self.execute_shortcut(shortcut),
            font=('Microsoft JhengHei', 9, 'bold'),
            bg=get_color('success', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=18,
            pady=6,
            cursor='hand2'
        )
        execute_btn.pack(anchor='center')
        
        # 滑鼠效果
        def on_enter(e):
            execute_btn.config(bg=get_color('success_hover', theme_mode))
        
        def on_leave(e):
            execute_btn.config(bg=get_color('success', theme_mode))
        
        execute_btn.bind('<Enter>', on_enter)
        execute_btn.bind('<Leave>', on_leave)
    
    def execute_shortcut(self, shortcut):
        """執行快捷鍵"""
        try:
            # 記錄到最近執行
            from recent_shortcuts import add_recent
            add_recent(shortcut)
            
            # 檢查是否為自定義快捷鍵且使用 CMD 指令
            if shortcut.get('custom') and shortcut.get('exec_type') == 'cmd':
                # 執行 CMD 指令
                self.master.withdraw()
                self.master.update()
                self.master.after(100, lambda: self._execute_cmd(shortcut))
            else:
                # 執行按鍵組合
                self.master.withdraw()
                self.master.update()
                self.master.after(100, lambda: self._do_execute(shortcut))
            
        except Exception as e:
            print(f"執行快捷鍵時出錯: {e}")
            messagebox.showerror("錯誤", f"執行快捷鍵時出錯: {e}")
    
    def _execute_cmd(self, shortcut):
        """執行 CMD 指令"""
        try:
            import subprocess
            
            # 獲取執行值
            exec_value = shortcut.get('exec_value', '')
            
            if not exec_value:
                print("執行內容為空")
                self.master.deiconify()
                return
            
            # 執行指令
            subprocess.Popen(exec_value, shell=True)
            
            # 短暫延遲
            time.sleep(0.2)
            
            # 顯示回饋
            self.show_feedback()
            
            # 恢復視窗
            self.master.after(1000, self.master.deiconify)
            
        except Exception as e:
            print(f"執行 CMD 指令時出錯: {e}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("錯誤", f"執行 CMD 指令時出錯: {e}")
            self.master.deiconify()
    
    def _do_execute(self, shortcut):
        """實際執行快捷鍵"""
        try:
            # 先隱藏視窗，避免干擾系統級快捷鍵
            self.master.withdraw()
            
            # 確保視窗完全隱藏
            self.master.update()
            time.sleep(0.1)
            
            # 檢查是否為需要特殊處理的系統功能
            if self.execute_special_function(shortcut):
                # 已通過特殊 API 執行，顯示回饋並恢復視窗
                self.show_feedback()
                self.master.after(1000, self.master.deiconify)
                return
            
            # 轉換按鍵名稱為虛擬鍵碼
            keys_to_press = []
            for key_name in shortcut['keys']:
                vk_code = self.get_virtual_key_code(key_name)
                if vk_code:
                    keys_to_press.append(vk_code)
            
            # 使用 SendInput API 發送按鍵事件
            inputs = []
            
            # 按下所有按鍵
            for vk_code in keys_to_press:
                extra = ctypes.c_ulong(0)
                ii = INPUT()
                ii.type = 1  # INPUT_KEYBOARD
                ii.union.ki = KEYBDINPUT(
                    wVk=vk_code,
                    wScan=0,
                    dwFlags=KEYEVENTF_EXTENDEDKEY if vk_code in [0x5B, 0x5C] else 0,  # Win 鍵需要擴展標誌
                    time=0,
                    dwExtraInfo=ctypes.pointer(extra)
                )
                inputs.append(ii)
            
            # 釋放所有按鍵（反序）
            for vk_code in reversed(keys_to_press):
                extra = ctypes.c_ulong(0)
                ii = INPUT()
                ii.type = 1  # INPUT_KEYBOARD
                ii.union.ki = KEYBDINPUT(
                    wVk=vk_code,
                    wScan=0,
                    dwFlags=(KEYEVENTF_EXTENDEDKEY if vk_code in [0x5B, 0x5C] else 0) | KEYEVENTF_KEYUP,
                    time=0,
                    dwExtraInfo=ctypes.pointer(extra)
                )
                inputs.append(ii)
            
            # 發送所有輸入事件
            input_array = (INPUT * len(inputs))(*inputs)
            ctypes.windll.user32.SendInput(len(inputs), input_array, ctypes.sizeof(INPUT))
            
            # 延遲以確保快捷鍵執行
            time.sleep(0.2)
            
            # 顯示回饋
            self.show_feedback()
            
            # 恢復視窗
            self.master.after(1000, self.master.deiconify)
            
        except Exception as e:
            print(f"執行快捷鍵時出錯: {e}")
            import traceback
            traceback.print_exc()
            self.master.deiconify()
    
    def execute_special_function(self, shortcut):
        """執行需要特殊 API 的系統功能
        返回 True 表示已執行，False 表示需要使用標準鍵盤模擬"""
        keys = shortcut['keys']
        
        try:
            # Win + L: 鎖定電腦
            if keys == ['Win', 'L']:
                ctypes.windll.user32.LockWorkStation()
                return True
            
            # Win + D: 顯示桌面（使用 Shell.Application）
            if keys == ['Win', 'D']:
                # 最小化所有視窗
                ctypes.windll.user32.keybd_event(0x5B, 0, 0, 0)  # Win down
                ctypes.windll.user32.keybd_event(0x4D, 0, 0, 0)  # M down
                time.sleep(0.05)
                ctypes.windll.user32.keybd_event(0x4D, 0, 2, 0)  # M up
                ctypes.windll.user32.keybd_event(0x5B, 0, 2, 0)  # Win up
                return True
            
            # Ctrl + Shift + Esc: 任務管理員
            if set(keys) == {'Ctrl', 'Shift', 'Esc'}:
                import subprocess
                subprocess.Popen('taskmgr.exe')
                return True
            
            # Win + E: 檔案總管
            if keys == ['Win', 'E']:
                import subprocess
                subprocess.Popen('explorer.exe')
                return True
            
            # Win + R: 執行對話框
            if keys == ['Win', 'R']:
                import subprocess
                subprocess.Popen(['rundll32.exe', 'shell32.dll,#61'])
                return True
            
            # Win + I: 設定
            if keys == ['Win', 'I']:
                import subprocess
                subprocess.Popen('start ms-settings:', shell=True)
                return True
            
            # Win + S: 搜尋
            if keys == ['Win', 'S']:
                import subprocess
                subprocess.Popen('start search:', shell=True)
                return True
            
        except Exception as e:
            print(f"執行特殊功能時出錯: {e}")
            import traceback
            traceback.print_exc()
            return False
        
        return False
    
    def get_virtual_key_code(self, key_name):
        """將按鍵名稱轉換為 Windows 虛擬鍵碼"""
        # 特殊鍵映射 (使用十六進制常量)
        special_keys = {
            'Ctrl': 0x11,      # VK_CONTROL
            'Alt': 0x12,       # VK_MENU
            'Shift': 0x10,     # VK_SHIFT
            'Win': 0x5B,       # VK_LWIN
            'Enter': 0x0D,     # VK_RETURN
            'Esc': 0x1B,       # VK_ESCAPE
            'Tab': 0x09,       # VK_TAB
            'Space': 0x20,     # VK_SPACE
            'Backspace': 0x08, # VK_BACK
            'Delete': 0x2E,    # VK_DELETE
            'Home': 0x24,      # VK_HOME
            'End': 0x23,       # VK_END
            'Up': 0x26,        # VK_UP
            'Down': 0x28,      # VK_DOWN
            'Left': 0x25,      # VK_LEFT
            'Right': 0x27,     # VK_RIGHT
            'F1': 0x70,        # VK_F1
            'F2': 0x71,        # VK_F2
            'F3': 0x72,        # VK_F3
            'F4': 0x73,        # VK_F4
            'F5': 0x74,        # VK_F5
            'F6': 0x75,        # VK_F6
            'F7': 0x76,        # VK_F7
            'F8': 0x77,        # VK_F8
            'F9': 0x78,        # VK_F9
            'F10': 0x79,       # VK_F10
            'F11': 0x7A,       # VK_F11
            'F12': 0x7B,       # VK_F12
            'PrtScn': 0x2C,    # VK_SNAPSHOT
            '+': 0x6B,         # VK_ADD (數字鍵盤+)
            '.': 0xBE,         # VK_OEM_PERIOD
        }
        
        if key_name in special_keys:
            return special_keys[key_name]
        else:
            # 普通字符鍵
            if len(key_name) == 1:
                # 轉換為大寫字母的虛擬鍵碼
                return ord(key_name.upper())
            else:
                # 其他特殊情況
                return None
    
    def show_feedback(self):
        """顯示視覺回饋"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        # 創建回饋視窗
        feedback = tk.Toplevel(self.master)
        feedback.wm_overrideredirect(True)
        feedback.attributes('-topmost', True)
        feedback.attributes('-alpha', 0.9)
        
        # 內容
        frame = tk.Frame(feedback, bg=get_color('success', theme_mode), relief=tk.SOLID, borderwidth=2)
        frame.pack()
        
        label = tk.Label(
            frame,
            text='✓ ' + get_text('executed', lang),
            font=('Microsoft JhengHei', 12, 'bold'),
            bg=get_color('success', theme_mode),
            fg='white',
            padx=30,
            pady=15
        )
        label.pack()
        
        # 居中顯示
        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        feedback.update_idletasks()
        x = (screen_width - feedback.winfo_width()) // 2
        y = (screen_height - feedback.winfo_height()) // 2
        feedback.wm_geometry(f"+{x}+{y}")
        
        # 自動關閉
        feedback.after(1000, feedback.destroy)
