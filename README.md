# 挤墨

水墨风的挤黑头解压小游戏。鼻子上的黑头是墨点：按住一颗，先蓄力，再看它一截截卷着挤出来。挤出来的墨飞进砚台，整只鼻子挤干净后盖一方「净」字印。

在线玩：<https://jethro9753.github.io/jimo/>

## 文件

- `index.html`：游戏本体。单文件，没有外部依赖，毛笔字体的子集已经内嵌在里面。双击能直接玩，放到任何静态托管上也能用。
- `tools/build_font.py`：从马善政毛笔楷书（`_font/MaShanZheng-Regular.ttf`，SIL OFL 1.1，许可见 `_font/OFL.txt`）里取出页面用到的字，内嵌进 `index.html`。

## 改了中文文案以后

页面里的字形是按当前用到的字裁出来的。新增或改动中文以后，要重新生成字体子集，否则新字会退回到系统字体显示：

```bash
pip install fonttools brotli
python tools/build_font.py index.html _font/MaShanZheng-Regular.ttf
```

## 调试

网址后面加 `?debug`，可以在控制台用 `window.__jimo` 暂停、逐帧推进、模拟按住某颗黑头、放大画面。
