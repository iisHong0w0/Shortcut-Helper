# -*- coding: utf-8 -*-
"""
虛擬鍵盤 GUI 模組
"""

import tkinter as tk
from tkinter import ttk, messagebox
import os
import webbrowser
from PIL import Image, ImageTk
from shortcuts_data import KEYBOARD_LAYOUT, KEY_WIDTHS, get_keys_with_shortcuts, get_all_shortcuts_with_key, search_shortcuts
from localization import get_text
from config import config
from theme import get_color

class KeyboardGUI:
    def __init__(self, master, on_key_click=None, on_settings_click=None, on_custom_shortcuts_click=None):
        self.master = master
        self.on_key_click = on_key_click
        self.on_settings_click = on_settings_click
        self.on_custom_shortcuts_click = on_custom_shortcuts_click
        
        self.keys_with_shortcuts = get_keys_with_shortcuts()
        self.key_buttons = {}
        self.search_frame = None
        self.search_results_frame = None
        self.tooltip = None
        self.logo_image = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """設置UI"""
        theme_mode = config.get('theme_mode', 'dark')
        
        # 主框架
        self.main_frame = tk.Frame(self.master, bg=get_color('bg_primary', theme_mode))
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 頂部工具列
        self.create_toolbar()
        
        # 搜尋框
        self.create_search_bar()
        
        # 鍵盤框架
        self.keyboard_frame = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode))
        self.keyboard_frame.pack(fill=tk.BOTH, expand=False, pady=10)
        
        # 創建鍵盤
        self.create_keyboard()
        
        # 最近執行區域
        self.create_recent_section()
    
    def create_toolbar(self):
        """創建工具列"""
        theme_mode = config.get('theme_mode', 'dark')
        toolbar = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode), height=40)
        toolbar.pack(fill=tk.X, pady=(0, 5))
        
        # 標題與 Logo 區域
        lang = config.get('language', 'zh')
        title_container = tk.Frame(toolbar, bg=get_color('bg_primary', theme_mode))
        title_container.pack(side=tk.LEFT, padx=5)

        logo_path = os.path.join(os.path.dirname(__file__), 'logo.png')
        if os.path.exists(logo_path):
            try:
                image = Image.open(logo_path)
                image = image.resize((28, 28), Image.LANCZOS)
                logo_image = ImageTk.PhotoImage(image)
                self.logo_image = logo_image
                logo_label = tk.Label(
                    title_container,
                    image=logo_image,
                    bg=get_color('bg_primary', theme_mode)
                )
                logo_label.pack(side=tk.LEFT, padx=(0, 5))
            except Exception as e:
                print(f"載入 logo.png 失敗: {e}")

        title_label = tk.Label(
            title_container,
            text=get_text('title', lang),
            font=('Microsoft JhengHei', 14, 'bold'),
            bg=get_color('bg_primary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        title_label.pack(side=tk.LEFT)
        
        # GitHub 按鈕
        def open_github():
            webbrowser.open_new('https://github.com/iisHong0w0/Shortcut-Helper')
        github_btn = tk.Button(
            toolbar,
            text='GitHub',
            command=open_github,
            font=('Microsoft JhengHei', 10),
            bg=get_color('accent', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        github_btn.pack(side=tk.RIGHT, padx=5)

        # 設定按鈕
        settings_btn = tk.Button(
            toolbar,
            text=get_text('settings', lang),
            command=self.on_settings_click,
            font=('Microsoft JhengHei', 10),
            bg=get_color('btn_primary', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        settings_btn.pack(side=tk.RIGHT, padx=5)
        
        # 自訂快捷鍵按鈕
        def handle_custom_click():
            if self.on_custom_shortcuts_click:
                self.on_custom_shortcuts_click()
        custom_btn = tk.Button(
            toolbar,
            text=get_text('custom_shortcuts', lang),
            command=handle_custom_click,
            font=('Microsoft JhengHei', 10),
            bg=get_color('accent', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor='hand2'
        )
        custom_btn.pack(side=tk.RIGHT, padx=5)
    
    def create_search_bar(self):
        """創建搜尋欄"""
        theme_mode = config.get('theme_mode', 'dark')
        self.search_frame = tk.Frame(self.main_frame, bg=get_color('bg_primary', theme_mode))
        self.search_frame.pack(fill=tk.X, pady=(0, 10))
        
        lang = config.get('language', 'zh')
        
        # 搜尋輸入框
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search_change)
        
        search_entry = tk.Entry(
            self.search_frame,
            textvariable=self.search_var,
            font=('Microsoft JhengHei', 11),
            bg=get_color('input_bg', theme_mode),
            fg=get_color('input_fg', theme_mode),
            relief=tk.FLAT,
            insertbackground=get_color('input_fg', theme_mode)
        )
        search_entry.pack(fill=tk.X, ipady=8, padx=5)
        
        # 設置 placeholder
        placeholder = get_text('search_placeholder', lang)
        search_entry.insert(0, placeholder)
        search_entry.config(fg=get_color('text_muted', theme_mode))
        
        def on_focus_in(event):
            if search_entry.get() == placeholder:
                search_entry.delete(0, tk.END)
                search_entry.config(fg=get_color('input_fg', theme_mode))
        
        def on_focus_out(event):
            if not search_entry.get():
                search_entry.insert(0, placeholder)
                search_entry.config(fg=get_color('text_muted', theme_mode))
        
        search_entry.bind('<FocusIn>', on_focus_in)
        search_entry.bind('<FocusOut>', on_focus_out)
        
        # 搜尋結果框架
        self.search_results_frame = tk.Frame(self.search_frame, bg=get_color('bg_secondary', theme_mode))
    
    def on_search_change(self, *args):
        """搜尋變更處理"""
        query = self.search_var.get()
        lang = config.get('language', 'zh')
        placeholder = get_text('search_placeholder', lang)
        theme_mode = config.get('theme_mode', 'dark')
        
        # 確保 search_results_frame 存在且不為 None
        if not hasattr(self, 'search_results_frame') or self.search_results_frame is None:
            return
        
        # 清除搜尋結果
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()
        self.search_results_frame.pack_forget()
        
        # 如果搜尋框為空或是 placeholder，重設所有按鍵高亮
        if not query or query == placeholder:
            self.reset_all_keys_highlight()
            return
        
        # 執行搜尋
        results = search_shortcuts(query, lang)
        
        if results:
            # 顯示搜尋結果
            self.search_results_frame.pack(fill=tk.BOTH, pady=(5, 0))
            
            # 標題
            title = tk.Label(
                self.search_results_frame,
                text=get_text('search_results', lang),
                font=('Microsoft JhengHei', 10, 'bold'),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_primary', theme_mode),
                anchor='w'
            )
            title.pack(fill=tk.X, padx=10, pady=(5, 5))
            
            # 創建可滾動的結果列表
            canvas = tk.Canvas(self.search_results_frame, bg=get_color('bg_secondary', theme_mode), height=150, highlightthickness=0)
            scrollbar = tk.Scrollbar(self.search_results_frame, orient=tk.VERTICAL, command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=get_color('bg_secondary', theme_mode))
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            # 顯示結果
            for result in results[:10]:  # 限制顯示前10個結果
                self.create_search_result_item(scrollable_frame, result)
            
            canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=(0, 10))
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=(0, 10), padx=(0, 10))
            
            # 高亮搜尋到的按鍵
            self.highlight_search_keys([r['key'] for r in results])
        else:
            # 沒有結果
            self.search_results_frame.pack(fill=tk.X, pady=(5, 0))
            no_result = tk.Label(
                self.search_results_frame,
                text=get_text('no_results', lang),
                font=('Microsoft JhengHei', 10),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_muted', theme_mode),
                pady=10
            )
            no_result.pack()
            self.reset_all_keys_highlight()
    
    def create_search_result_item(self, parent, result):
        """創建搜尋結果項目"""
        theme_mode = config.get('theme_mode', 'dark')
        
        item_frame = tk.Frame(parent, bg=get_color('bg_tertiary', theme_mode))
        item_frame.pack(fill=tk.X, padx=5, pady=2)
        
        # 快捷鍵組合
        keys_text = ' + '.join(result['keys'])
        keys_label = tk.Label(
            item_frame,
            text=keys_text,
            font=('Microsoft JhengHei', 10, 'bold'),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('accent', theme_mode),
            anchor='w'
        )
        keys_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # 功能描述
        action_label = tk.Label(
            item_frame,
            text=result['action'],
            font=('Microsoft JhengHei', 10),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            anchor='w'
        )
        action_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # 點擊跳轉到詳細頁面
        item_frame.bind('<Button-1>', lambda e: self.on_key_click(result['key']) if self.on_key_click else None)
        keys_label.bind('<Button-1>', lambda e: self.on_key_click(result['key']) if self.on_key_click else None)
        action_label.bind('<Button-1>', lambda e: self.on_key_click(result['key']) if self.on_key_click else None)
        
        # 滑鼠效果
        def on_enter(e):
            hover_color = get_color('bg_tertiary', theme_mode)
            item_frame.config(bg=hover_color)
            keys_label.config(bg=hover_color)
            action_label.config(bg=hover_color)
        
        def on_leave(e):
            normal_color = get_color('bg_tertiary', theme_mode)
            item_frame.config(bg=normal_color)
            keys_label.config(bg=normal_color)
            action_label.config(bg=normal_color)
        
        item_frame.bind('<Enter>', on_enter)
        item_frame.bind('<Leave>', on_leave)
        keys_label.bind('<Enter>', on_enter)
        keys_label.bind('<Leave>', on_leave)
        action_label.bind('<Enter>', on_enter)
        action_label.bind('<Leave>', on_leave)
    
    def highlight_search_keys(self, keys):
        """高亮顯示搜尋到的按鍵"""
        self.reset_all_keys_highlight()
        theme_mode = config.get('theme_mode', 'dark')
        accent_color = get_color('accent', theme_mode)
        
        for key in keys:
            if key in self.key_buttons:
                self.key_buttons[key].config(bg=accent_color)
    
    def reset_all_keys_highlight(self):
        """重設所有按鍵高亮"""
        theme_mode = config.get('theme_mode', 'dark')
        accent_color = get_color('accent', theme_mode)
        normal_color = get_color('bg_tertiary', theme_mode)
        
        for key, button in self.key_buttons.items():
            if key in self.keys_with_shortcuts:
                button.config(bg=accent_color)
            else:
                button.config(bg=normal_color)
    
    def create_keyboard(self):
        """創建鍵盤佈局"""
        theme_mode = config.get('theme_mode', 'dark')
        accent_color = get_color('accent', theme_mode)
        normal_color = get_color('bg_tertiary', theme_mode)
        text_color = get_color('text_primary', theme_mode)
        
        for row_idx, row in enumerate(KEYBOARD_LAYOUT):
            row_frame = tk.Frame(self.keyboard_frame, bg=get_color('bg_primary', theme_mode))
            row_frame.pack(pady=2)
            
            for key in row:
                width = KEY_WIDTHS.get(key, 1) * 4  # 基礎寬度
                has_shortcut = key in self.keys_with_shortcuts
                
                btn = tk.Button(
                    row_frame,
                    text=key,
                    font=('Microsoft JhengHei', 9),
                    bg=accent_color if has_shortcut else normal_color,
                    fg=text_color,
                    relief=tk.RAISED,
                    borderwidth=2,
                    width=int(width),
                    height=2,
                    cursor='hand2' if has_shortcut else 'arrow'
                )
                btn.pack(side=tk.LEFT, padx=2)
                
                # 儲存按鈕引用
                self.key_buttons[key] = btn
                
                if has_shortcut:
                    # 綁定事件
                    btn.bind('<Enter>', lambda e, k=key: self.on_key_hover(k))
                    btn.bind('<Leave>', lambda e: self.hide_tooltip())
                    btn.bind('<Button-1>', lambda e, k=key: self.on_key_click(k) if self.on_key_click else None)
        
        # 創建 tooltip
        self.tooltip = None
    
    def refresh_keyboard(self):
        """重新整理鍵盤顯示（包含自訂快捷鍵）"""
        # 重新載入按鍵資料
        self.keys_with_shortcuts = get_keys_with_shortcuts()
        
        # 清除現有按鈕
        for child in self.keyboard_frame.winfo_children():
            child.destroy()
        self.key_buttons.clear()
        
        # 重新建立鍵盤
        self.create_keyboard()

    def on_key_hover(self, key):
        """按鍵懸停處理"""
        shortcuts = get_all_shortcuts_with_key(key)
        if not shortcuts:
            return
        
        # 先清理現有的 tooltip
        self.hide_tooltip()
        
        lang = config.get('language', 'zh')
        theme_mode = config.get('theme_mode', 'dark')
        action_key = 'action_zh' if lang == 'zh' else 'action_en'
        
        # 創建 tooltip
        self.tooltip = tk.Toplevel(self.master)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.attributes('-topmost', True)
        
        # 內容框架
        frame = tk.Frame(self.tooltip, bg=get_color('bg_secondary', theme_mode), relief=tk.SOLID, borderwidth=1)
        frame.pack()
        
        # 標題
        title = tk.Label(
            frame,
            text=get_text('hover_shortcuts', lang),
            font=('Microsoft JhengHei', 9, 'bold'),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            anchor='w'
        )
        title.pack(padx=10, pady=(5, 2), anchor='w')
        
        # 快捷鍵列表
        for shortcut in shortcuts[:5]:  # 限制顯示前5個
            keys_text = ' + '.join(shortcut['keys'])
            action_text = shortcut[action_key]
            
            text = f"{keys_text}  →  {action_text}"
            label = tk.Label(
                frame,
                text=text,
                font=('Microsoft JhengHei', 8),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_secondary', theme_mode),
                anchor='w'
            )
            label.pack(padx=10, pady=1, anchor='w')
        
        # 提示點擊查看更多
        if len(shortcuts) > 5 or True:
            more = tk.Label(
                frame,
                text=get_text('click_for_details', lang),
                font=('Microsoft JhengHei', 8, 'italic'),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('accent', theme_mode),
                anchor='w'
            )
            more.pack(padx=10, pady=(2, 5), anchor='w')
        
        # 定位 tooltip（在滑鼠旁邊）
        x = self.master.winfo_pointerx() + 10
        y = self.master.winfo_pointery() + 10
        self.tooltip.wm_geometry(f"+{x}+{y}")
        
        # 綁定清理事件
        self.tooltip.bind('<Destroy>', lambda e: self._on_tooltip_destroy())
        
        # 設置自動清理定時器（5秒後自動清理）
        self.tooltip.after(5000, self.hide_tooltip)
    
    def hide_tooltip(self):
        """隱藏 tooltip"""
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None
    
    def _on_tooltip_destroy(self):
        """tooltip 被銷毀時的回調"""
        self.tooltip = None
    
    def cleanup_all_tooltips(self):
        """清理所有 tooltip"""
        self.hide_tooltip()
    
    def create_recent_section(self):
        """創建最近執行區域"""
        theme_mode = config.get('theme_mode', 'dark')
        lang = config.get('language', 'zh')
        
        # 最近執行框架
        recent_frame = tk.Frame(self.main_frame, bg=get_color('bg_secondary', theme_mode))
        recent_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # 標題
        title_frame = tk.Frame(recent_frame, bg=get_color('bg_secondary', theme_mode))
        title_frame.pack(fill=tk.X, padx=15, pady=(10, 5))
        
        title_label = tk.Label(
            title_frame,
            text='最近執行' if lang == 'zh' else 'Recent Executions',
            font=('Microsoft JhengHei', 12, 'bold'),
            bg=get_color('bg_secondary', theme_mode),
            fg=get_color('text_primary', theme_mode)
        )
        title_label.pack(side=tk.LEFT)
        
        # 清空按鈕
        clear_btn = tk.Button(
            title_frame,
            text='清空' if lang == 'zh' else 'Clear',
            font=('Microsoft JhengHei', 9),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            relief=tk.FLAT,
            padx=10,
            pady=3,
            cursor='hand2',
            command=self.clear_recent
        )
        clear_btn.pack(side=tk.RIGHT)
        
        # 最近執行列表容器
        self.recent_list_frame = tk.Frame(recent_frame, bg=get_color('bg_secondary', theme_mode))
        self.recent_list_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))
        
        # 載入最近執行
        self.load_recent()
    
    def load_recent(self):
        """載入最近執行記錄"""
        from recent_shortcuts import get_recent
        
        if not hasattr(self, 'recent_list_frame') or not self.recent_list_frame or not self.recent_list_frame.winfo_exists():
            return

        # 清空現有內容
        for widget in self.recent_list_frame.winfo_children():
            widget.destroy()
        
        recent = get_recent()
        theme_mode = config.get('theme_mode', 'dark')
        lang = config.get('language', 'zh')
        
        if not recent:
            # 顯示空狀態
            empty_label = tk.Label(
                self.recent_list_frame,
                text='尚無執行記錄' if lang == 'zh' else 'No recent executions',
                font=('Microsoft JhengHei', 10),
                bg=get_color('bg_secondary', theme_mode),
                fg=get_color('text_muted', theme_mode)
            )
            empty_label.pack(pady=20)
            return
        
        # 顯示最近執行項目
        for shortcut in recent:
            self.create_recent_item(self.recent_list_frame, shortcut)
    
    def create_recent_item(self, parent, shortcut):
        """創建最近執行項目"""
        theme_mode = config.get('theme_mode', 'dark')
        lang = config.get('language', 'zh')
        action_key = 'action_zh' if lang == 'zh' else 'action_en'
        
        # 項目框架
        item_frame = tk.Frame(parent, bg=get_color('bg_tertiary', theme_mode))
        item_frame.pack(fill=tk.X, pady=3)
        
        # 內容框架
        content_frame = tk.Frame(item_frame, bg=get_color('bg_tertiary', theme_mode))
        content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # 快捷鍵組合
        keys_text = ' + '.join(shortcut.get('keys', []))
        keys_label = tk.Label(
            content_frame,
            text=keys_text,
            font=('Microsoft JhengHei', 10, 'bold'),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('accent', theme_mode),
            anchor='w'
        )
        keys_label.pack(side=tk.LEFT, padx=(0, 15))
        
        # 功能描述
        action_text = shortcut.get(action_key, '')
        action_label = tk.Label(
            content_frame,
            text=action_text,
            font=('Microsoft JhengHei', 10),
            bg=get_color('bg_tertiary', theme_mode),
            fg=get_color('text_primary', theme_mode),
            anchor='w'
        )
        action_label.pack(side=tk.LEFT)
        
        # 執行按鈕
        execute_btn = tk.Button(
            item_frame,
            text='⚡ ' + ('執行' if lang == 'zh' else 'Execute'),
            font=('Microsoft JhengHei', 9, 'bold'),
            bg=get_color('success', theme_mode),
            fg='white',
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor='hand2',
            command=lambda s=shortcut: self.execute_recent_shortcut(s)
        )
        execute_btn.pack(side=tk.RIGHT, padx=10)
        
        # 滑鼠懸停效果
        def on_enter(e):
            item_frame.config(bg=get_color('bg_primary', theme_mode))
            content_frame.config(bg=get_color('bg_primary', theme_mode))
            keys_label.config(bg=get_color('bg_primary', theme_mode))
            action_label.config(bg=get_color('bg_primary', theme_mode))
        
        def on_leave(e):
            item_frame.config(bg=get_color('bg_tertiary', theme_mode))
            content_frame.config(bg=get_color('bg_tertiary', theme_mode))
            keys_label.config(bg=get_color('bg_tertiary', theme_mode))
            action_label.config(bg=get_color('bg_tertiary', theme_mode))
        
        item_frame.bind('<Enter>', on_enter)
        item_frame.bind('<Leave>', on_leave)
        content_frame.bind('<Enter>', on_enter)
        content_frame.bind('<Leave>', on_leave)
        keys_label.bind('<Enter>', on_enter)
        keys_label.bind('<Leave>', on_leave)
        action_label.bind('<Enter>', on_enter)
        action_label.bind('<Leave>', on_leave)
    
    def execute_recent_shortcut(self, shortcut):
        """執行最近執行的快捷鍵"""
        try:
            # 通知外部執行（主程式負責切換頁面）
            if self.on_key_click:
                self.on_key_click(shortcut.get('primary_key', shortcut['keys'][-1]))
                self.master.after(150, lambda: self._execute_via_detail(shortcut))
            else:
                self._execute_via_detail(shortcut)
        except Exception as e:
            print(f"最近執行快捷鍵失敗: {e}")
    
    def _execute_via_detail(self, shortcut):
        """使用暫時的 DetailPage 執行快捷鍵後立即銷毀"""
        from detail_page import DetailPage
        
        temp_page = DetailPage(self.master, shortcut.get('primary_key', ''), on_back=None)
        temp_page.execute_shortcut(shortcut)
        if hasattr(temp_page, 'main_frame') and temp_page.main_frame.winfo_exists():
            temp_page.main_frame.destroy()
        self.master.after(200, self.load_recent)
    
    def clear_recent(self):
        """清空最近執行記錄"""
        from recent_shortcuts import clear_recent
        
        if messagebox.askyesno("確認", "確定要清空最近執行記錄嗎？"):
            clear_recent()
            self.load_recent()
    
    def update_language(self):
        """更新語言"""
        # 清理 tooltip 後再更新
        self.cleanup_all_tooltips()
        self.main_frame.destroy()
        self.setup_ui()