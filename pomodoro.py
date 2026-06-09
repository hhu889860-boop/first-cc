"""
桌面番茄钟 - Pomodoro Timer
双击即可运行，无需额外依赖
"""
import tkinter as tk
from tkinter import messagebox


# ── 配置 ──────────────────────────────────────────────
WORK_DURATION = 25 * 60   # 工作时长 25 分钟
BREAK_DURATION = 5 * 60   # 休息时长 5 分钟


class PomodoroApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("番茄钟")
        self.root.geometry("320x280")
        self.root.resizable(False, False)
        self.root.configure(bg="#fff0f0")

        # 居中显示窗口
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - 320) // 2
        y = (self.root.winfo_screenheight() - 280) // 2
        self.root.geometry(f"+{x}+{y}")

        # 状态变量
        self.is_running = False
        self.is_work_mode = True          # True=工作, False=休息
        self.remaining = WORK_DURATION    # 剩余秒数
        self.timer_id = None              # after() 返回的 id
        self.completed = 0                # 已完成番茄数

        self._build_ui()
        self._update_display()

    # ── 界面构建 ──────────────────────────────────────
    def _build_ui(self):
        # 标题
        tk.Label(
            self.root, text="🍅 番茄钟", font=("Microsoft YaHei", 18, "bold"),
            bg="#fff0f0", fg="#c0392b"
        ).pack(pady=(18, 8))

        # 倒计时
        self.time_label = tk.Label(
            self.root, text="25:00", font=("Courier", 48, "bold"),
            bg="#fff0f0", fg="#2c3e50"
        )
        self.time_label.pack(pady=4)

        # 状态标签
        self.status_label = tk.Label(
            self.root, text="工作中", font=("Microsoft YaHei", 12),
            bg="#fff0f0", fg="#e74c3c"
        )
        self.status_label.pack(pady=2)

        # 按钮区
        btn_frame = tk.Frame(self.root, bg="#fff0f0")
        btn_frame.pack(pady=12)

        btn_style = dict(
            font=("Microsoft YaHei", 11), width=6, relief="groove", cursor="hand2"
        )
        self.start_btn = tk.Button(
            btn_frame, text="开始", command=self.start,
            bg="#27ae60", fg="white", activebackground="#2ecc71", **btn_style
        )
        self.start_btn.grid(row=0, column=0, padx=6)

        self.pause_btn = tk.Button(
            btn_frame, text="暂停", command=self.pause,
            bg="#f39c12", fg="white", activebackground="#f1c40f", **btn_style
        )
        self.pause_btn.grid(row=0, column=1, padx=6)

        self.reset_btn = tk.Button(
            btn_frame, text="重置", command=self.reset,
            bg="#e74c3c", fg="white", activebackground="#c0392b", **btn_style
        )
        self.reset_btn.grid(row=0, column=2, padx=6)

        # 番茄计数
        self.count_label = tk.Label(
            self.root, text="今日完成: 0 个番茄 🍅",
            font=("Microsoft YaHei", 10), bg="#fff0f0", fg="#7f8c8d"
        )
        self.count_label.pack(pady=6)

    # ── 显示更新 ──────────────────────────────────────
    def _update_display(self):
        mins, secs = divmod(self.remaining, 60)
        self.time_label.config(text=f"{mins:02d}:{secs:02d}")

        if self.is_work_mode:
            self.status_label.config(text="工作中", fg="#e74c3c")
            self.root.configure(bg="#fff0f0")
            self.time_label.config(bg="#fff0f0", fg="#2c3e50")
            self.status_label.config(bg="#fff0f0")
            self.count_label.config(bg="#fff0f0")
            for w in self.root.winfo_children():
                if isinstance(w, tk.Frame):
                    w.config(bg="#fff0f0")
        else:
            self.status_label.config(text="休息中", fg="#27ae60")
            self.root.configure(bg="#eafaf1")
            self.time_label.config(bg="#eafaf1", fg="#27ae60")
            self.status_label.config(bg="#eafaf1")
            self.count_label.config(bg="#eafaf1")
            for w in self.root.winfo_children():
                if isinstance(w, tk.Frame):
                    w.config(bg="#eafaf1")

    # ── 计时逻辑 ──────────────────────────────────────
    def _tick(self):
        if not self.is_running:
            return

        self.remaining -= 1
        self._update_display()

        if self.remaining <= 0:
            self.is_running = False
            self._on_timer_end()
            return

        self.timer_id = self.root.after(1000, self._tick)

    def _on_timer_end(self):
        """计时结束处理"""
        if self.is_work_mode:
            self.completed += 1
            self.count_label.config(text=f"今日完成: {self.completed} 个番茄 🍅")
            messagebox.showinfo(
                "🍅 番茄钟",
                f"工作结束！已完成 {self.completed} 个番茄。\n该休息 5 分钟了！"
            )
            self.is_work_mode = False
            self.remaining = BREAK_DURATION
        else:
            messagebox.showinfo("🍅 番茄钟", "休息结束！开始新的番茄吧！")
            self.is_work_mode = True
            self.remaining = WORK_DURATION

        self.start_btn.config(state="normal")
        self._update_display()

    # ── 按钮回调 ──────────────────────────────────────
    def start(self):
        if not self.is_running:
            self.is_running = True
            self.start_btn.config(state="disabled")
            self._tick()

    def pause(self):
        if self.is_running:
            self.is_running = False
            if self.timer_id is not None:
                self.root.after_cancel(self.timer_id)
                self.timer_id = None
            self.start_btn.config(state="normal")

    def reset(self):
        self.is_running = False
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.is_work_mode = True
        self.remaining = WORK_DURATION
        self.start_btn.config(state="normal")
        self._update_display()


# ── 入口 ──────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroApp(root)
    root.mainloop()
