from pathlib import Path
import re
from kivy.app import App
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import StringProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.image import Image
from kivy.utils import platform

BG = (16/255, 9/255, 15/255, 1)

KV = r'''
#:import dp kivy.metrics.dp
<NavButton@Button>:
    background_normal: ''
    background_color: (0.36,0.20,0.49,1)
    color: (0.92,0.84,0.74,1)
    bold: True
    size_hint_y: None
    height: dp(48)
    font_size: '14sp'
<CardLabel@Label>:
    color: (0.92,0.84,0.74,1)
    size_hint_y: None
    height: self.texture_size[1] + dp(14)
    text_size: self.width, None
    halign: 'right'
    valign: 'middle'
<HomeScreen>:
    name: 'home'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(18)
        spacing: dp(14)
        canvas.before:
            Color:
                rgba: (0.063,0.035,0.059,1)
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(90)
            spacing: dp(12)
            Image:
                source: app.logo_path
                size_hint_x: None
                width: dp(76)
                allow_stretch: True
                keep_ratio: True
            BoxLayout:
                orientation: 'vertical'
                Label:
                    text: 'PyNova'
                    color: (0.92,0.84,0.74,1)
                    bold: True
                    font_size: '30sp'
                    halign: 'left'
                    valign: 'bottom'
                    text_size: self.size
                Label:
                    text: 'Mobile Developer Tools'
                    color: (0.74,0.66,0.72,1)
                    font_size: '12sp'
                    halign: 'left'
                    valign: 'top'
                    text_size: self.size
        Label:
            text: 'ابزارهای توسعه پایتون، در گوشی شما'
            color: (1,0.97,0.94,1)
            font_size: '18sp'
            size_hint_y: None
            height: dp(52)
        NavButton:
            text: 'Python → APK  |  بررسی پروژه'
            on_release: app.root.current = 'apk'
        NavButton:
            text: 'Icon Studio  |  ساخت آیکون'
            on_release: app.root.current = 'icon'
        Widget:
        Label:
            text: 'نسخه موبایل PyNova\nPython → EXE مخصوص ویندوز است و در نسخه اندروید اجرا نمی‌شود.'
            color: (0.74,0.66,0.72,1)
            halign: 'center'
            text_size: self.width, None
            size_hint_y: None
            height: dp(70)
<ApkScreen>:
    name: 'apk'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(14)
        spacing: dp(9)
        canvas.before:
            Color:
                rgba: (0.063,0.035,0.059,1)
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            NavButton:
                text: 'بازگشت'
                size_hint_x: None
                width: dp(90)
                on_release: app.root.current = 'home'
            Label:
                text: 'Python → APK'
                color: (0.92,0.84,0.74,1)
                bold: True
                font_size: '20sp'
        Label:
            text: 'یک فایل .py یا پوشه پروژه را انتخاب کن تا نوع پروژه بررسی شود.'
            color: (0.74,0.66,0.72,1)
            size_hint_y: None
            height: dp(52)
            text_size: self.width, None
            halign: 'right'
        BoxLayout:
            size_hint_y: None
            height: dp(46)
            spacing: dp(8)
            NavButton:
                text: 'انتخاب فایل پایتون'
                on_release: app.open_picker('apk_file')
            NavButton:
                text: 'انتخاب پوشه پروژه'
                on_release: app.open_picker('apk_folder')
        Label:
            id: selected_path
            text: 'هنوز چیزی انتخاب نشده است'
            color: (0.92,0.84,0.74,1)
            size_hint_y: None
            height: dp(50)
            text_size: self.width, None
            halign: 'left'
        ScrollView:
            do_scroll_x: False
            Label:
                id: report
                text: 'گزارش تشخیص در این قسمت نمایش داده می‌شود.'
                color: (0.92,0.84,0.74,1)
                size_hint_y: None
                height: max(self.texture_size[1] + dp(30), dp(150))
                text_size: self.width - dp(20), None
                halign: 'right'
                valign: 'top'
        Label:
            text: 'توجه: تشخیص پروژه با ساخت واقعی APK متفاوت است. برای ساخت APK به محیط Linux/WSL، Buildozer، Android SDK/NDK و Java نیاز است.'
            color: (0.80,0.58,0.68,1)
            size_hint_y: None
            height: dp(82)
            text_size: self.width, None
            halign: 'right'
<IconScreen>:
    name: 'icon'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(14)
        spacing: dp(9)
        canvas.before:
            Color:
                rgba: (0.063,0.035,0.059,1)
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            NavButton:
                text: 'بازگشت'
                size_hint_x: None
                width: dp(90)
                on_release: app.root.current = 'home'
            Label:
                text: 'Icon Studio'
                color: (0.92,0.84,0.74,1)
                bold: True
                font_size: '20sp'
        Label:
            text: 'عکس را انتخاب کن؛ خروجی PNG مربعی با برش مرکزی و بدون کشیدگی ساخته می‌شود.'
            color: (0.74,0.66,0.72,1)
            size_hint_y: None
            height: dp(62)
            text_size: self.width, None
            halign: 'right'
        NavButton:
            text: 'انتخاب عکس از حافظه'
            on_release: app.open_picker('image')
        Image:
            id: preview
            source: ''
            fit_mode: 'contain'
        Label:
            id: image_info
            text: 'هنوز عکسی انتخاب نشده است'
            color: (0.92,0.84,0.74,1)
            size_hint_y: None
            height: dp(38)
        NavButton:
            text: 'ساخت PNG آیکون'
            on_release: app.export_icon()
        Label:
            id: export_info
            text: 'فایل خروجی در پوشه خصوصی برنامه ذخیره می‌شود.'
            color: (0.74,0.66,0.72,1)
            size_hint_y: None
            height: dp(48)
            text_size: self.width, None
            halign: 'center'
'''

class HomeScreen(Screen): pass
class ApkScreen(Screen): pass
class IconScreen(Screen): pass

class PyNovaMobile(App):
    logo_path = StringProperty('')
    selected_image = None
    selected_project = None

    def build(self):
        self.title = 'PyNova'
        self.logo_path = str(Path(__file__).parent / 'assets' / 'pynova-logo.png')
        Builder.load_string(KV)
        sm = ScreenManager()
        sm.add_widget(HomeScreen())
        sm.add_widget(ApkScreen())
        sm.add_widget(IconScreen())
        return sm

    def popup_message(self, title, message):
        box = BoxLayout(orientation='vertical', padding=dp(14), spacing=dp(10))
        lbl = Label(text=message, halign='right', valign='middle')
        lbl.bind(size=lambda inst, val: setattr(inst, 'text_size', val))
        box.add_widget(lbl)
        from kivy.uix.button import Button
        btn = Button(text='باشه', size_hint_y=None, height=dp(44), background_normal='', background_color=(0.47,0.11,0.26,1))
        box.add_widget(btn)
        pop = Popup(title=title, content=box, size_hint=(.88,.42))
        btn.bind(on_release=pop.dismiss)
        pop.open()

    def open_picker(self, mode):
        start = str(Path.home())
        chooser = FileChooserListView(path=start, dirselect=(mode == 'apk_folder'), filters=['*.png','*.jpg','*.jpeg','*.webp'] if mode == 'image' else (['*.py'] if mode == 'apk_file' else []))
        layout = BoxLayout(orientation='vertical', spacing=dp(6), padding=dp(8))
        layout.add_widget(chooser)
        from kivy.uix.button import Button
        actions = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(6))
        ok = Button(text='انتخاب', background_normal='', background_color=(0.47,0.11,0.26,1))
        cancel = Button(text='لغو', background_normal='', background_color=(0.22,0.12,0.22,1))
        actions.add_widget(ok); actions.add_widget(cancel); layout.add_widget(actions)
        pop = Popup(title='انتخاب فایل یا پوشه', content=layout, size_hint=(.96,.9))
        cancel.bind(on_release=pop.dismiss)
        def chosen(*_):
            if not chooser.selection:
                self.popup_message('انتخاب', 'ابتدا یک مورد انتخاب کن.')
                return
            path = Path(chooser.selection[0])
            pop.dismiss()
            if mode == 'image': self.load_image(path)
            elif mode == 'apk_file': self.inspect_project(path, path)
            else: self.inspect_project(path, None)
        ok.bind(on_release=chosen)
        pop.open()

    def load_image(self, path):
        try:
            from PIL import Image as PILImage
            im = PILImage.open(path).convert('RGBA')
            self.selected_image = (im, path)
            screen = self.root.get_screen('icon')
            screen.ids.preview.source = str(path)
            screen.ids.preview.reload()
            screen.ids.image_info.text = f'{path.name}  •  {im.width} × {im.height}'
            screen.ids.export_info.text = 'آماده ساخت آیکون است.'
        except Exception as e:
            self.popup_message('خطا در تصویر', str(e))

    def export_icon(self):
        if not self.selected_image:
            self.popup_message('انتخاب عکس', 'ابتدا یک عکس انتخاب کن.')
            return
        try:
            from PIL import Image as PILImage
            im, path = self.selected_image
            w, h = im.size
            side = min(w, h)
            left, top = (w-side)//2, (h-side)//2
            im = im.crop((left, top, left+side, top+side)).resize((1024,1024), PILImage.Resampling.LANCZOS)
            outdir = Path(self.user_data_dir) / 'PyNova-Icons'
            outdir.mkdir(parents=True, exist_ok=True)
            out = outdir / (path.stem + '_icon.png')
            im.save(out, format='PNG')
            self.root.get_screen('icon').ids.export_info.text = f'ساخته شد: {out}'
            self.popup_message('انجام شد', f'آیکون PNG ذخیره شد:\n{out}')
        except Exception as e:
            self.popup_message('خطا', str(e))

    def inspect_project(self, path, entry_file=None):
        root = Path(entry_file).parent if entry_file else Path(path)
        evidence = []
        for name in ('buildozer.spec','pyproject.toml','requirements.txt','Pipfile'):
            f = root / name
            if f.is_file():
                try: content = f.read_text(encoding='utf-8', errors='ignore').lower()
                except Exception: content = ''
                if 'kivy' in content or f.name == 'buildozer.spec': evidence.append('Kivy')
                if any(x in content for x in ('toga','briefcase','beeware')): evidence.append('BeeWare')
        if entry_file:
            try: src = Path(entry_file).read_text(encoding='utf-8', errors='ignore').lower()
            except Exception: src = ''
            if re.search(r'(^|\n)\s*(from|import)\s+kivy\b', src): evidence.append('Kivy')
            if re.search(r'(^|\n)\s*(from|import)\s+toga\b', src): evidence.append('BeeWare')
        framework = 'Kivy' if (root/'buildozer.spec').exists() or 'Kivy' in evidence else ('BeeWare' if 'BeeWare' in evidence else None)
        report = f'مسیر انتخاب‌شده:\n{entry_file or root}\n\n'
        if framework == 'Kivy': report += 'تشخیص: Kivy ✓\nبرای ساخت APK معمولاً از Buildozer استفاده می‌شود.'
        elif framework == 'BeeWare': report += 'تشخیص: BeeWare ✓\nبرای ساخت APK از Briefcase استفاده می‌شود.'
        else: report += 'چارچوب Kivy یا BeeWare تشخیص داده نشد. فایل ساده Python به‌تنهایی APK نمی‌شود؛ ابتدا باید برای اندروید آماده شود.'
        report += '\n\nاین صفحه فقط پروژه را بررسی می‌کند و APK نمی‌سازد.'
        screen = self.root.get_screen('apk')
        screen.ids.selected_path.text = str(entry_file or root)
        screen.ids.report.text = report

if __name__ == '__main__':
    PyNovaMobile().run()
