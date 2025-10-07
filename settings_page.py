# -*- coding: utf-8 -*-
"""
設置頁面模組
"""

import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
from localization import get_text, get_language_name
from config import config
from theme import get_color

class SettingsPage:
    def __init__(self, master, on_back=None, on_save=None):
        self.master = master
        self.on_back = on_back
        self.on_save = on_save
        
        # 臨時儲存設定
        self.temp_config = config.config.copy()
        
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
        toolbar.pack(fill=tk.X, pady=(0, 20))
        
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
        title_label = tk.Label(
            toolbar,
            text=get_text('settings_title', lang),
            font=('Microsoft JhengHei', 14, 'bold'),
            bg=get_color('bg_primary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        title_label.pack(side=tk.LEFT, padx=20)
        
        # 設置表單
        self.create_settings_form()
        
        # 底部按鈕
        self.create_bottom_buttons()
    
    def create_settings_form(self):
        """創建設置表單"""
        lang = config.get('language', 'zh')
        
        # 表單容器
        form_frame = tk.Frame(self.main_frame, bg='#1e1e1e')
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # 1. 語言設置
        self.create_setting_item(
            form_frame,
            get_text('language', lang),
            self.create_language_selector
        )
        
        # 2. 觸發模式
        self.create_setting_item(
            form_frame,
            get_text('trigger_mode', lang),
            self.create_trigger_mode_selector
        )
        
        # 3. 透明度
        self.create_setting_item(
            form_frame,
            get_text('transparency', lang),
            self.create_transparency_slider
        )
        
        # 4. 長按時間
        self.create_setting_item(
            form_frame,
            get_text('hold_time', lang),
            self.create_hold_time_input
        )
        
        # 5. 主題模式
        self.create_setting_item(
            form_frame,
            get_text('theme_mode', lang),
            self.create_theme_mode_selector
        )
    
    def create_setting_item(self, parent, label_text, widget_creator):
        """創建設置項目"""
        theme_mode = config.get('theme_mode', 'dark')
        
        # 項目容器
        item_frame = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode))
        item_frame.pack(fill=tk.X, pady=10, padx=10)
        
        # 標籤
        label = tk.Label(
            item_frame,
            text=label_text,
            font=('Microsoft JhengHei', 11),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            anchor='w'
        )
        label.pack(side=tk.LEFT, padx=15, pady=15)
        
        # 控制元件容器
        widget_frame = tk.Frame(item_frame, bg=get_color('bg_secondary', theme_mode))
        widget_frame.pack(side=tk.RIGHT, padx=15, pady=10)
        
        # 創建控制元件
        widget_creator(widget_frame)
    
    def create_language_selector(self, parent):
        """創建語言選擇器"""
        theme_mode = config.get('theme_mode', 'dark')
        languages = ['zh', 'en']
        
        self.language_var = tk.StringVar(value=self.temp_config.get('language', 'zh'))
        
        for lang_code in languages:
            rb = tk.Radiobutton(
                parent,
                text=get_language_name(lang_code),
                variable=self.language_var,
                value=lang_code,
                font=('Microsoft JhengHei', 10),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_primary', theme_mode),
                selectcolor=get_color('bg_tertiary', theme_mode),
                activebackground=get_color('bg_secondary', theme_mode),
                activeforeground=get_color('text_primary', theme_mode),
                command=lambda: self.update_temp_config('language', self.language_var.get())
            )
            rb.pack(side=tk.LEFT, padx=5)
    
    def create_trigger_mode_selector(self, parent):
        """創建觸發模式選擇器"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        self.trigger_mode_var = tk.StringVar(value=self.temp_config.get('trigger_mode', 'hold'))
        
        modes = [
            ('hold', get_text('hold_mode', lang)),
            ('toggle', get_text('toggle_mode', lang))
        ]
        
        for mode_value, mode_text in modes:
            rb = tk.Radiobutton(
                parent,
                text=mode_text,
                variable=self.trigger_mode_var,
                value=mode_value,
                font=('Microsoft JhengHei', 10),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_primary', theme_mode),
                selectcolor=get_color('bg_tertiary', theme_mode),
                activebackground=get_color('bg_secondary', theme_mode),
                activeforeground=get_color('text_primary', theme_mode),
                command=lambda: self.update_temp_config('trigger_mode', self.trigger_mode_var.get())
            )
            rb.pack(side=tk.LEFT, padx=5)
    
    def create_transparency_slider(self, parent):
        """創建透明度滑桿"""
        theme_mode = config.get('theme_mode', 'dark')
        container = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode))
        container.pack(fill=tk.X)
        
        self.transparency_var = tk.IntVar(value=self.temp_config.get('transparency', 95))
        
        # 值標籤
        value_label = tk.Label(
            container,
            text=f"{self.transparency_var.get()}%",
            font=('Microsoft JhengHei', 10),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            width=5
        )
        value_label.pack(side=tk.RIGHT, padx=(10, 0))
        
        # 滑桿
        slider = tk.Scale(
            container,
            from_=50,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.transparency_var,
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            troughcolor=get_color('bg_tertiary', theme_mode),
            highlightthickness=0,
            showvalue=0,
            length=200,
            command=lambda v: [
                value_label.config(text=f"{v}%"),
                self.update_temp_config('transparency', int(v))
            ]
        )
        slider.pack(side=tk.LEFT)
    
    def create_hold_time_input(self, parent):
        """創建長按時間輸入框"""
        theme_mode = config.get('theme_mode', 'dark')
        container = tk.Frame(parent, bg=get_color('bg_secondary', theme_mode))
        container.pack()
        
        self.hold_time_var = tk.StringVar(value=str(self.temp_config.get('hold_time', 300)))
        
        entry = tk.Entry(
            container,
            textvariable=self.hold_time_var,
            font=('Microsoft JhengHei', 10),
            bg=get_color('input_bg', theme_mode),
            fg=get_color('input_fg', theme_mode),
            relief=tk.FLAT,
            width=10,
            justify=tk.CENTER
        )
        entry.pack(side=tk.LEFT)
        
        # 驗證輸入
        def validate_hold_time(*args):
            try:
                value = int(self.hold_time_var.get())
                if 100 <= value <= 2000:
                    self.update_temp_config('hold_time', value)
                    entry.config(bg=get_color('input_bg', theme_mode))
                else:
                    entry.config(bg=get_color('error', theme_mode))
            except ValueError:
                entry.config(bg=get_color('error', theme_mode))
        
        self.hold_time_var.trace('w', validate_hold_time)
        
        # 單位標籤
        unit_label = tk.Label(
            container,
            text='ms',
            font=('Microsoft JhengHei', 10),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_muted', theme_mode)
        )
        unit_label.pack(side=tk.LEFT, padx=(5, 0))
    
    def create_theme_mode_selector(self, parent):
        """創建主題模式選擇器"""
        from theme import get_theme_name, get_theme_name_en
        
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        self.theme_mode_var = tk.StringVar(value=self.temp_config.get('theme_mode', 'dark'))
        
        modes = [
            ('dark', get_theme_name('dark') if lang == 'zh' else get_theme_name_en('dark')),
            ('light', get_theme_name('light') if lang == 'zh' else get_theme_name_en('light'))
        ]
        
        for mode_value, mode_text in modes:
            rb = tk.Radiobutton(
                parent,
                text=mode_text,
                variable=self.theme_mode_var,
                value=mode_value,
                font=('Microsoft JhengHei', 10),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_primary', theme_mode),
                selectcolor=get_color('bg_tertiary', theme_mode),
                activebackground=get_color('bg_secondary', theme_mode),
                activeforeground=get_color('text_primary', theme_mode),
                command=lambda: self.update_temp_config('theme_mode', self.theme_mode_var.get())
            )
            rb.pack(side=tk.LEFT, padx=5)
    
    def create_bottom_buttons(self):
        """創建底部按鈕"""
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        
        button_frame = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode))
        button_frame.pack(fill=tk.X, pady=(20, 0), padx=20)
        
        # 儲存按鈕
        save_btn = tk.Button(
            button_frame,
            text=get_text('save', lang),
            command=self.save_settings,
            font=('Microsoft JhengHei', 11, 'bold'),
            bg=get_color('success', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor='hand2'
        )
        save_btn.pack(side=tk.RIGHT, padx=5)
        
        # 取消按鈕
        cancel_btn = tk.Button(
            button_frame,
            text=get_text('cancel', lang),
            command=self.on_back,
            font=('Microsoft JhengHei', 11),
            bg=get_color('btn_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor='hand2'
        )
        cancel_btn.pack(side=tk.RIGHT, padx=5)
    
    def update_temp_config(self, key, value):
        """更新臨時配置"""
        self.temp_config[key] = value
    
    def save_settings(self):
        """儲存設置"""
        lang = config.get('language', 'zh')
        
        # 驗證輸入
        try:
            hold_time = int(self.hold_time_var.get())
            if not (100 <= hold_time <= 2000):
                messagebox.showerror(
                    get_text('invalid_input', lang),
                    '長按時間必須在 100-2000 毫秒之間' if lang == 'zh' else 'Hold time must be between 100-2000 ms'
                )
                return
        except ValueError:
            messagebox.showerror(
                get_text('invalid_input', lang),
                '請輸入有效的數字' if lang == 'zh' else 'Please enter a valid number'
            )
            return
        
        # 儲存配置
        for key, value in self.temp_config.items():
            config.set(key, value)
        
        if config.save():
            messagebox.showinfo(
                get_text('settings_title', lang),
                get_text('settings_saved', lang)
            )
            
            # 回調
            if self.on_save:
                self.on_save()
            
            # 返回
            if self.on_back:
                self.on_back()
        else:
            messagebox.showerror(
                get_text('settings_title', lang),
                '儲存設定失敗' if lang == 'zh' else 'Failed to save settings'
            )

